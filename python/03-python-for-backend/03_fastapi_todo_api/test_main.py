"""
Tests for the Todo API. Run with:  pytest -q

TestClient calls the app in-process (no network, no running server), so tests are fast.
Each test gets a brand-new temporary database through monkeypatch + tmp_path, so tests can
never affect each other or your real data.
"""
import pytest
from fastapi.testclient import TestClient

import main

AUTH = {"X-API-Key": "test-key"}


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("TODO_DB", str(tmp_path / "test.db"))
    monkeypatch.setenv("API_KEY", "test-key")
    return TestClient(main.app)


def make(client, title="write tests"):
    response = client.post("/todos", json={"title": title}, headers=AUTH)
    assert response.status_code == 201
    return response.json()


def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_create_returns_201_and_the_new_todo(client):
    assert make(client) == {"id": 1, "title": "write tests", "done": False}


def test_writes_require_the_api_key(client):
    assert client.post("/todos", json={"title": "x"}).status_code == 401
    assert client.post("/todos", json={"title": "x"}, headers={"X-API-Key": "wrong"}).status_code == 401
    assert client.get("/todos").status_code == 200  # reads are public in this demo


def test_validation_errors_are_422(client):
    assert client.post("/todos", json={"title": ""}, headers=AUTH).status_code == 422
    assert client.post("/todos", json={}, headers=AUTH).status_code == 422
    assert client.post("/todos", json={"title": "x" * 101}, headers=AUTH).status_code == 422
    assert client.get("/todos/abc").status_code == 422  # path parameter must be an int
    assert client.get("/todos?limit=0").status_code == 422


def test_list_and_filter(client):
    make(client, "a")
    make(client, "b")
    client.patch("/todos/2", json={"done": True}, headers=AUTH)
    assert [t["title"] for t in client.get("/todos").json()] == ["a", "b"]
    assert [t["title"] for t in client.get("/todos?done=true").json()] == ["b"]
    assert [t["title"] for t in client.get("/todos?done=false").json()] == ["a"]
    assert len(client.get("/todos?limit=1").json()) == 1


def test_get_one_and_404(client):
    make(client)
    assert client.get("/todos/1").json()["title"] == "write tests"
    assert client.get("/todos/99").status_code == 404


def test_patch_changes_only_what_was_sent(client):
    make(client)
    assert client.patch("/todos/1", json={"done": True}, headers=AUTH).json() == {
        "id": 1, "title": "write tests", "done": True}
    assert client.patch("/todos/1", json={"title": "renamed"}, headers=AUTH).json() == {
        "id": 1, "title": "renamed", "done": True}
    assert client.patch("/todos/99", json={"done": True}, headers=AUTH).status_code == 404


def test_delete(client):
    make(client)
    assert client.delete("/todos/1", headers=AUTH).status_code == 204
    assert client.get("/todos/1").status_code == 404
    assert client.delete("/todos/1", headers=AUTH).status_code == 404
    assert client.delete("/todos/1").status_code == 401
