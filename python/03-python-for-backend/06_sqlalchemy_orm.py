"""
PYTHON FOR BACKEND 6: SQLAlchemy ORM (same authors-and-books database as lesson 2)

Setup:  pip install "sqlalchemy>=2"       Run it:  python3 06_sqlalchemy_orm.py

WHAT AN ORM IS
An Object-Relational Mapper lets you work with Python classes and objects while it writes the SQL.
It does NOT replace knowing SQL: you will read the SQL it generates, and some queries are clearer
in raw SQL. Learn SQL first (lesson 2), then use the ORM to save typing and avoid mistakes.

SQL (lesson 2)                          SQLAlchemy (this lesson)
  CREATE TABLE books (...)                class Book(Base): ...  (a "model")
  INSERT INTO books ...                   session.add(Book(...)); session.commit()
  SELECT * FROM books WHERE price > 7     select(Book).where(Book.price > 7)
  JOIN authors ON ...                     book.author   or   select(...).join(Author.books)
  GROUP BY / COUNT                        func.count(...), .group_by(...)
  BEGIN ... COMMIT / ROLLBACK             the Session: commit() / rollback() / `with session.begin():`

THE SESSION IS A "UNIT OF WORK"
Objects you load stay in the session's identity map (asking for the same row twice gives the SAME
Python object). Change attributes and the session notices ("dirty tracking"); commit() sends all
the changes in one transaction. Use ONE session per request or per task, and close it afterwards.

THE TRAP EVERY ORM USER MEETS: THE N+1 QUERY PROBLEM
Loading 100 authors, then touching `author.books` in a loop, runs 1 query for the authors plus 100
more for their books. Ask for the related rows up front with selectinload() (shown below), and
count your queries in tests.

MIGRATIONS
`Base.metadata.create_all(engine)` is fine for learning and tests. In production, schema changes
are applied with migrations (Alembic): `alembic revision --autogenerate -m "add pages"` then
`alembic upgrade head`. Migrations are versioned, reviewed in Git, and reversible.
"""
from typing import List, Optional

from sqlalchemy import ForeignKey, String, create_engine, event, func, select
from sqlalchemy.engine import Engine
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship, selectinload


class Base(DeclarativeBase):
    pass


class Author(Base):
    __tablename__ = "authors"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)
    books: Mapped[List["Book"]] = relationship(back_populates="author", cascade="all, delete-orphan")


class Book(Base):
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    year: Mapped[Optional[int]]  # Optional[...] means the column allows NULL
    price: Mapped[float]
    author_id: Mapped[int] = mapped_column(ForeignKey("authors.id"))
    author: Mapped[Author] = relationship(back_populates="books")


def make_engine() -> Engine:
    engine = create_engine("sqlite://")  # an in-memory database, thrown away at the end
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        session.add_all([
            Author(name="Orwell", books=[Book(title="1984", year=1949, price=9.5),
                                         Book(title="Animal Farm", year=1945, price=7.0)]),
            Author(name="Austen", books=[Book(title="Emma", year=1815, price=8.0)]),
            Author(name="Borges"),
        ])  # the relationship fills in author_id for us
        session.commit()
    return engine


class StatementCounter:
    """Counts SQL statements sent to the database, so a test can catch N+1 problems."""

    def __init__(self, engine: Engine) -> None:
        self.count = 0
        event.listen(engine, "before_cursor_execute", self.on_execute)

    def on_execute(self, conn, cursor, statement, parameters, context, executemany) -> None:  # type: ignore[no-untyped-def]
        self.count += 1


def querying() -> None:
    engine = make_engine()
    with Session(engine) as s:
        books = s.scalars(select(Book).order_by(Book.price)).all()
        assert [b.title for b in books] == ["Animal Farm", "Emma", "1984"]
        assert [b.title for b in s.scalars(select(Book).where(Book.price > 7.5, Book.year > 1900))] == ["1984"]

        rows = s.execute(
            select(Author.name, func.count(Book.id))
            .join(Author.books, isouter=True)  # LEFT JOIN: keeps Borges, who has no books
            .group_by(Author.id)
            .order_by(func.count(Book.id).desc(), Author.name)
        ).all()
        assert [tuple(row) for row in rows] == [("Orwell", 2), ("Austen", 1), ("Borges", 0)]

        orwell = s.scalars(select(Author).where(Author.name == "Orwell")).one()  # .one() demands exactly one row
        assert sorted(b.title for b in orwell.books) == ["1984", "Animal Farm"]  # follow the relationship
        assert orwell.books[0].author is orwell  # and back again
        assert s.get(Author, orwell.id) is orwell  # identity map: the same object, no second query


def writing_and_transactions() -> None:
    engine = make_engine()
    with Session(engine) as s:
        emma = s.scalars(select(Book).where(Book.title == "Emma")).one()
        emma.price = 10.0  # just assign: the session notices the change
        assert emma in s.dirty
        s.commit()
    with Session(engine) as s:
        assert s.scalars(select(Book.price).where(Book.title == "Emma")).one() == 10.0

        s.add(Author(name="Orwell"))  # violates UNIQUE
        try:
            s.commit()
        except IntegrityError:
            s.rollback()  # after ANY failure: roll back, then the session is usable again
        else:
            raise AssertionError("the database should have refused a duplicate author")
        assert s.scalar(select(func.count()).select_from(Author)) == 3

    try:
        with Session(engine) as s, s.begin():  # one transaction: everything inside succeeds or nothing does
            s.add(Author(name="Cortazar"))
            s.add(Author(name="Orwell"))  # fails, so Cortazar is rolled back too
    except IntegrityError:
        pass
    with Session(engine) as s:
        assert s.scalars(select(Author).where(Author.name == "Cortazar")).first() is None

    with Session(engine) as s:
        s.delete(s.scalars(select(Author).where(Author.name == "Orwell")).one())
        s.commit()  # cascade="all, delete-orphan" also deleted Orwell's books
        assert s.scalar(select(func.count()).select_from(Book)) == 1


def the_n_plus_one_problem() -> None:
    engine = make_engine()
    counter = StatementCounter(engine)

    with Session(engine) as s:
        counter.count = 0
        for author in s.scalars(select(Author)).all():
            len(author.books)  # lazy load: one extra query for EACH author
        lazy = counter.count

    with Session(engine) as s:
        counter.count = 0
        for author in s.scalars(select(Author).options(selectinload(Author.books))).all():
            len(author.books)  # already loaded by one extra query for ALL authors
        eager = counter.count

    assert lazy == 4  # 1 for the authors + 3 (one per author)
    assert eager == 2  # 1 for the authors + 1 for all their books


EXERCISES = """
1. Add a Review model (book_id, rating, text) and print each book's average rating with func.avg.
2. Write a function that returns the titles of every book by authors with at least two books.
3. Turn on SQL logging with create_engine(..., echo=True) and read the SQL for each query above.
4. Add `pages` to Book, then write the Alembic migration for it (pip install alembic; alembic init).
5. Make the N+1 test fail on purpose, then fix it with selectinload. Compare with joinedload.
"""


def main() -> None:
    for section in (querying, writing_and_transactions, the_n_plus_one_problem):
        section()
        print(f"  ok  {section.__name__}")
    print("OK")


if __name__ == "__main__":
    main()
