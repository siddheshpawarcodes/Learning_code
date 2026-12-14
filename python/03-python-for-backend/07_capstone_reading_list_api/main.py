"""
CAPSTONE: Reading List API. Users register, log in, and track the books they want to read.

Run:   uvicorn main:app --reload        then open http://127.0.0.1:8000/docs
Test:  pytest -q

What this project brings together from the track:
  HTTP + REST design (lesson 1)  ->  resources, correct status codes, pagination
  SQL + ORM (lessons 2, 6)       ->  SQLAlchemy models, a session per request
  FastAPI + Pydantic (lesson 3)  ->  validated input, documented output, dependency injection
  Security (lesson 4)            ->  hashed passwords, JWT bearer tokens, roles, no data leaks
  Testing (industry skills)      ->  one test file that exercises every rule below
"""
import os
from typing import List, Optional

from fastapi import Depends, FastAPI, HTTPException, Query, Response
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from db import Book, User, get_session
from schemas import BookIn, BookOut, BookPage, BookUpdate, LoginIn, RegisterIn, Status, TokenOut, UserOut
from security import create_token, decode_token, hash_password, verify_password

app = FastAPI(title="Reading List API", version="1.0.0")
bearer = HTTPBearer(auto_error=False)  # we raise our own 401 so every auth failure looks the same


# ---- dependencies: who is calling? ---------------------------------------------------------
def current_user(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(bearer),
    db: Session = Depends(get_session),
) -> User:
    user_id = decode_token(credentials.credentials) if credentials else None
    user = db.get(User, user_id) if user_id is not None else None
    if user is None:  # no header, bad token, expired token, or the user was deleted: all the same answer
        raise HTTPException(401, "Not authenticated", headers={"WWW-Authenticate": "Bearer"})
    return user


def require_admin(user: User = Depends(current_user)) -> User:
    if not user.is_admin:
        raise HTTPException(403, "Administrators only")  # authenticated, but not allowed
    return user


# ---- accounts ------------------------------------------------------------------------------
@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/auth/register", response_model=UserOut, status_code=201)
def register(body: RegisterIn, db: Session = Depends(get_session)):
    email = body.email.strip().lower()  # normalise so Asha@x.com and asha@x.com are one account
    if db.scalar(select(User).where(User.email == email)) is not None:
        raise HTTPException(409, "Email already registered")
    admin_email = os.environ.get("ADMIN_EMAIL", "").strip().lower()
    user = User(email=email, password_hash=hash_password(body.password),
                is_admin=bool(admin_email) and email == admin_email)
    db.add(user)
    try:
        db.commit()
    except IntegrityError:  # two simultaneous sign-ups: the UNIQUE constraint decides who wins
        db.rollback()
        raise HTTPException(409, "Email already registered")
    db.refresh(user)
    return user


@app.post("/auth/login", response_model=TokenOut)
def login(body: LoginIn, db: Session = Depends(get_session)):
    user = db.scalar(select(User).where(User.email == body.email.strip().lower()))
    if user is None:
        hash_password(body.password)  # burn the same time as a real check, so timing cannot reveal valid emails
        raise HTTPException(401, "Incorrect email or password")
    if not verify_password(body.password, user.password_hash):
        raise HTTPException(401, "Incorrect email or password")  # identical message: do not say which part was wrong
    return TokenOut(access_token=create_token(user.id))


@app.get("/me", response_model=UserOut)
def me(user: User = Depends(current_user)):
    return user


@app.get("/admin/users", response_model=List[UserOut])
def list_users(_: User = Depends(require_admin), db: Session = Depends(get_session)):
    return db.scalars(select(User).order_by(User.id)).all()


# ---- books (every query is scoped to the logged-in user) -------------------------------------
def owned_book(db: Session, user: User, book_id: int) -> Book:
    book = db.scalar(select(Book).where(Book.id == book_id, Book.owner_id == user.id))
    if book is None:
        raise HTTPException(404, "Book not found")  # 404, not 403: do not confirm that other people's ids exist
    return book


@app.post("/books", response_model=BookOut, status_code=201)
def add_book(body: BookIn, user: User = Depends(current_user), db: Session = Depends(get_session)):
    book = Book(**body.model_dump(), owner_id=user.id)  # the owner comes from the TOKEN, never from the request body
    db.add(book)
    db.commit()
    db.refresh(book)
    return book


@app.get("/books", response_model=BookPage)
def list_books(
    status: Optional[Status] = None,
    q: Optional[str] = Query(default=None, max_length=100, description="search in title or author"),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    user: User = Depends(current_user),
    db: Session = Depends(get_session),
):
    conditions = [Book.owner_id == user.id]
    if status is not None:
        conditions.append(Book.status == status)
    if q:
        pattern = f"%{q}%"  # still a bound parameter, so it is not SQL injection
        conditions.append(Book.title.ilike(pattern) | Book.author.ilike(pattern))
    total = db.scalar(select(func.count()).select_from(Book).where(*conditions)) or 0
    rows = db.scalars(select(Book).where(*conditions).order_by(Book.id).limit(limit).offset(offset)).all()
    return BookPage(items=[BookOut.model_validate(row) for row in rows], total=total, limit=limit, offset=offset)


@app.get("/books/{book_id}", response_model=BookOut)
def get_book(book_id: int, user: User = Depends(current_user), db: Session = Depends(get_session)):
    return owned_book(db, user, book_id)


@app.patch("/books/{book_id}", response_model=BookOut)
def update_book(book_id: int, body: BookUpdate, user: User = Depends(current_user),
                db: Session = Depends(get_session)):
    book = owned_book(db, user, book_id)
    for field, value in body.model_dump(exclude_unset=True).items():  # only fields the client sent...
        if value is not None:  # ...and explicit nulls are ignored
            setattr(book, field, value)
    db.commit()
    db.refresh(book)
    return book


@app.delete("/books/{book_id}", status_code=204)
def delete_book(book_id: int, user: User = Depends(current_user), db: Session = Depends(get_session)):
    db.delete(owned_book(db, user, book_id))
    db.commit()
    return Response(status_code=204)
