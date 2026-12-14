"""
Tests for the Reading List API. Run with:  pytest -q

Every security and data rule in main.py has a test here. When you change the API, change the tests
first. Each test gets its own throw-away SQLite file and a fast password-hash setting.
"""
from datetime import datetime, timedelta, timezone

import jwt
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

import db
import main
import security

PASSWORD = "correct horse battery"


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path / 'test.db'}")
    monkeypatch.setenv("SECRET_KEY", "test-secret-key-that-is-long-enough-1234567890")
    monkeypatch.setenv("PASSWORD_HASH_ITERATIONS", "1000")  # real default is 600000; tests need speed
    monkeypatch.delenv("ADMIN_EMAIL", raising=False)
    monkeypatch.delenv("APP_ENV", raising=False)
    return TestClient(main.app)


def signup(client, email="asha@example.com", password=PASSWORD):
    created = client.post("/auth/register", json={"email": email, "password": password})
    assert created.status_code == 201, created.text
    token = client.post("/auth/login", json={"email": email, "password": password}).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def add_book(client, headers, title="Dune", author="Frank Herbert", **extra):
    response = client.post("/books", json={"title": title, "author": author, **extra}, headers=headers)
    assert response.status_code == 201, response.text
    return response.json()


# ---- accounts and authentication ---------------------------------------------------------------
def test_register_login_and_me(client):
    created = client.post("/auth/register", json={"email": "Asha@Example.com ", "password": PASSWORD})
    assert created.status_code == 201
    assert created.json() == {"id": 1, "email": "asha@example.com", "is_admin": False}  # normalised, no password
    login = client.post("/auth/login", json={"email": "asha@example.com", "password": PASSWORD}).json()
    assert login["token_type"] == "bearer"
    me = client.get("/me", headers={"Authorization": f"Bearer {login['access_token']}"})
    assert me.json()["email"] == "asha@example.com"


def test_duplicate_email_is_409_even_with_different_capitals(client):
    signup(client)
    again = client.post("/auth/register", json={"email": "ASHA@example.com", "password": PASSWORD})
    assert again.status_code == 409


@pytest.mark.parametrize("payload", [
    {"email": "asha@example.com", "password": "short"},
    {"email": "not-an-email", "password": PASSWORD},
    {"email": "asha@example.com"},
])
def test_invalid_registration_is_422(client, payload):
    assert client.post("/auth/register", json=payload).status_code == 422


def test_wrong_password_and_unknown_email_look_identical(client):
    signup(client)
    wrong_password = client.post("/auth/login", json={"email": "asha@example.com", "password": "nope nope nope"})
    unknown_email = client.post("/auth/login", json={"email": "ghost@example.com", "password": PASSWORD})
    assert wrong_password.status_code == unknown_email.status_code == 401
    assert wrong_password.json() == unknown_email.json()  # nothing reveals which emails have accounts


def test_passwords_are_stored_hashed(client):
    signup(client)
    with Session(db.get_engine()) as session:
        stored = session.scalars(select(db.User)).one().password_hash
    assert stored.startswith("pbkdf2_sha256$") and PASSWORD not in stored


def test_protected_routes_reject_bad_tokens(client):
    now = datetime.now(timezone.utc)
    forged = jwt.encode({"sub": "1", "exp": now + timedelta(hours=1)}, "x" * 40, algorithm="HS256")
    expired = security.create_token(1, minutes=-1)
    for headers in ({}, {"Authorization": "Bearer garbage"}, {"Authorization": f"Bearer {forged}"},
                    {"Authorization": f"Bearer {expired}"}, {"Authorization": "Basic abc"}):
        assert client.get("/books", headers=headers).status_code == 401, headers
        assert client.get("/me", headers=headers).status_code == 401, headers


def test_a_token_for_a_deleted_user_is_rejected(client):
    headers = signup(client)
    with Session(db.get_engine()) as session:
        session.delete(session.scalars(select(db.User)).one())
        session.commit()
    assert client.get("/me", headers=headers).status_code == 401


def test_production_refuses_to_run_without_a_secret(client, monkeypatch):
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.delenv("SECRET_KEY")
    with pytest.raises(RuntimeError, match="SECRET_KEY"):
        security.create_token(1)


# ---- books -------------------------------------------------------------------------------------
def test_book_lifecycle(client):
    headers = signup(client)
    book = add_book(client, headers, pages=412)
    assert book == {"id": 1, "title": "Dune", "author": "Frank Herbert", "pages": 412, "status": "want", "rating": None}
    updated = client.patch("/books/1", json={"status": "done", "rating": 5}, headers=headers).json()
    assert updated["status"] == "done" and updated["rating"] == 5 and updated["title"] == "Dune"
    assert client.get("/books/1", headers=headers).json() == updated
    assert client.delete("/books/1", headers=headers).status_code == 204
    assert client.get("/books/1", headers=headers).status_code == 404


def test_users_cannot_see_or_change_each_others_books(client):
    asha, ben = signup(client, "asha@example.com"), signup(client, "ben@example.com")
    book = add_book(client, asha)
    assert client.get(f"/books/{book['id']}", headers=ben).status_code == 404
    assert client.patch(f"/books/{book['id']}", json={"rating": 1}, headers=ben).status_code == 404
    assert client.delete(f"/books/{book['id']}", headers=ben).status_code == 404
    assert client.get("/books", headers=ben).json()["total"] == 0
    assert client.get(f"/books/{book['id']}", headers=asha).json()["rating"] is None  # untouched


def test_the_owner_comes_from_the_token_not_the_request(client):
    asha, ben = signup(client, "asha@example.com"), signup(client, "ben@example.com")
    sneaky = client.post("/books", json={"title": "X", "author": "Y", "owner_id": 2}, headers=asha).json()
    assert client.get(f"/books/{sneaky['id']}", headers=asha).status_code == 200
    assert client.get(f"/books/{sneaky['id']}", headers=ben).status_code == 404


def test_filtering_searching_and_pagination(client):
    headers = signup(client)
    for number in range(1, 6):
        add_book(client, headers, title=f"Python {number}", author="Guido")
    add_book(client, headers, title="Cooking", author="Python Chef")
    add_book(client, headers, title="Gardening", author="Someone")
    client.patch("/books/2", json={"status": "done"}, headers=headers)

    page = client.get("/books?limit=3&offset=3", headers=headers).json()
    assert page["total"] == 7 and page["limit"] == 3 and page["offset"] == 3
    assert [b["id"] for b in page["items"]] == [4, 5, 6]
    assert client.get("/books?status=done", headers=headers).json()["total"] == 1
    assert client.get("/books?q=PYTHON", headers=headers).json()["total"] == 6  # title or author, any case
    assert client.get("/books?q=python&status=want", headers=headers).json()["total"] == 5


@pytest.mark.parametrize("payload", [
    {"title": "", "author": "A"},
    {"title": "T", "author": "A", "pages": 0},
    {"title": "T"},
])
def test_invalid_books_are_rejected(client, payload):
    assert client.post("/books", json=payload, headers=signup(client)).status_code == 422


@pytest.mark.parametrize("patch", [{"rating": 6}, {"rating": 0}, {"status": "finished"}])
def test_invalid_updates_are_rejected(client, patch):
    headers = signup(client)
    add_book(client, headers)
    assert client.patch("/books/1", json=patch, headers=headers).status_code == 422


@pytest.mark.parametrize("query", ["limit=0", "limit=101", "offset=-1", "status=nope"])
def test_invalid_query_parameters_are_rejected(client, query):
    assert client.get(f"/books?{query}", headers=signup(client)).status_code == 422


# ---- roles -------------------------------------------------------------------------------------
def test_admin_endpoint_needs_the_admin_role(client, monkeypatch):
    monkeypatch.setenv("ADMIN_EMAIL", "boss@example.com")
    boss, asha = signup(client, "boss@example.com"), signup(client, "asha@example.com")
    assert client.get("/admin/users", headers=asha).status_code == 403  # logged in, but not allowed
    assert client.get("/admin/users").status_code == 401  # not logged in at all
    users = client.get("/admin/users", headers=boss).json()
    assert [u["email"] for u in users] == ["boss@example.com", "asha@example.com"]
    assert users[0]["is_admin"] is True and "password" not in str(users)


def test_health_needs_no_login(client):
    assert client.get("/health").json() == {"status": "ok"}
