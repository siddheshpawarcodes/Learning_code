"""Database setup and ORM models (SQLAlchemy 2.x)."""
import os
from typing import Dict, Iterator, List, Optional

from sqlalchemy import ForeignKey, String, create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)  # UNIQUE: the database is the final guard
    password_hash: Mapped[str] = mapped_column(String(255))  # never the password itself
    is_admin: Mapped[bool] = mapped_column(default=False)
    books: Mapped[List["Book"]] = relationship(back_populates="owner", cascade="all, delete-orphan")


class Book(Base):
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    author: Mapped[str] = mapped_column(String(200))
    pages: Mapped[Optional[int]]
    status: Mapped[str] = mapped_column(String(20), default="want")  # want | reading | done
    rating: Mapped[Optional[int]]  # 1 to 5, set when finished
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    owner: Mapped[User] = relationship(back_populates="books")


_engines: Dict[str, Engine] = {}  # one engine (connection pool) per database URL


def get_engine() -> Engine:
    url = os.environ.get("DATABASE_URL", "sqlite:///./reading_list.db")
    if url not in _engines:
        options = {"connect_args": {"check_same_thread": False}} if url.startswith("sqlite") else {}
        engine = create_engine(url, **options)
        Base.metadata.create_all(engine)  # convenient for development; production uses migrations (Alembic)
        _engines[url] = engine
    return _engines[url]


def get_session() -> Iterator[Session]:
    """FastAPI dependency: one session per request, always closed afterwards."""
    with Session(get_engine()) as session:
        yield session
