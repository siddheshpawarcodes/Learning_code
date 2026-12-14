"""
PYTHON FOR BACKEND 2: SQL and databases with sqlite3 (standard library, no installs)

Run it:   python3 02_sql_with_sqlite3.py

SQLite is a full SQL database stored in one file (or in memory), so you can learn real SQL
with zero setup. The SQL below works almost unchanged on PostgreSQL and MySQL, which is what
production services usually run. Only the connection code and a few types differ.

THE FIVE THINGS THAT MATTER MOST
  1. ALWAYS pass values as parameters (the `?` placeholders). NEVER build SQL with f-strings:
     that is how SQL injection happens (demonstrated below).
  2. Constraints (NOT NULL, UNIQUE, CHECK, FOREIGN KEY) make the DATABASE refuse bad data,
     even if your Python code has a bug.
  3. A transaction is all-or-nothing: `with conn:` commits on success, rolls back on error.
  4. An index makes lookups on a column fast; without one the database scans every row.
  5. JOIN + GROUP BY lets the database do the counting and summing, not your Python loop.
"""
import sqlite3

SCHEMA = """
CREATE TABLE authors (
    id   INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);
CREATE TABLE books (
    id        INTEGER PRIMARY KEY,
    title     TEXT NOT NULL,
    year      INTEGER,
    price     REAL NOT NULL CHECK (price >= 0),
    author_id INTEGER NOT NULL REFERENCES authors(id) ON DELETE CASCADE
);
CREATE INDEX idx_books_author ON books(author_id);
"""


def connect():
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row  # rows act like dicts: row["title"]
    conn.execute("PRAGMA foreign_keys = ON")  # SQLite needs this switched on per connection
    conn.executescript(SCHEMA)
    return conn


def seed(conn):
    with conn:  # one transaction for the whole seed
        for name in ("Orwell", "Austen", "Borges"):
            conn.execute("INSERT INTO authors (name) VALUES (?)", (name,))
        conn.executemany(
            "INSERT INTO books (title, year, price, author_id) VALUES (?, ?, ?, ?)",
            [("1984", 1949, 9.5, 1), ("Animal Farm", 1945, 7.0, 1), ("Emma", 1815, 8.0, 2)],
        )


class BookRepo:
    """The 'repository' pattern: SQL lives in one class, the rest of the app calls methods."""

    def __init__(self, conn):
        self.conn = conn

    def add(self, title, year, price, author_id):
        with self.conn:
            cur = self.conn.execute(
                "INSERT INTO books (title, year, price, author_id) VALUES (?, ?, ?, ?)",
                (title, year, price, author_id))
        return cur.lastrowid  # the new primary key

    def get(self, book_id):
        row = self.conn.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
        return dict(row) if row else None  # fetchone() returns None when nothing matches

    def update_price(self, book_id, price):
        with self.conn:
            return self.conn.execute("UPDATE books SET price = ? WHERE id = ?", (price, book_id)).rowcount

    def delete(self, book_id):
        with self.conn:
            return self.conn.execute("DELETE FROM books WHERE id = ?", (book_id,)).rowcount


def crud():
    conn = connect()
    seed(conn)
    repo = BookRepo(conn)
    new_id = repo.add("Ficciones", 1944, 12.0, 3)
    assert repo.get(new_id)["title"] == "Ficciones"
    assert repo.update_price(new_id, 11.5) == 1 and repo.get(new_id)["price"] == 11.5
    assert repo.update_price(999, 1.0) == 0  # rowcount 0 = nothing matched (a 404 in an API)
    assert repo.delete(new_id) == 1 and repo.get(new_id) is None


def sql_injection():
    conn = connect()
    seed(conn)
    evil = "nobody' OR '1'='1"  # attacker-controlled text
    unsafe = f"SELECT name FROM authors WHERE name = '{evil}'"  # NEVER do this
    assert len(conn.execute(unsafe).fetchall()) == 3  # the attacker just read EVERY row
    safe = conn.execute("SELECT name FROM authors WHERE name = ?", (evil,)).fetchall()
    assert safe == []  # as a parameter it is just an odd-looking name


def joins_and_aggregates():
    conn = connect()
    seed(conn)
    rows = conn.execute("""
        SELECT a.name, COUNT(b.id) AS books, ROUND(AVG(b.price), 2) AS avg_price
        FROM authors a LEFT JOIN books b ON b.author_id = a.id   -- LEFT keeps authors with 0 books
        GROUP BY a.id
        ORDER BY books DESC, a.name
    """).fetchall()
    assert [(r["name"], r["books"], r["avg_price"]) for r in rows] == [
        ("Orwell", 2, 8.25), ("Austen", 1, 8.0), ("Borges", 0, None)]  # AVG of nothing is NULL
    prolific = conn.execute("""
        SELECT a.name FROM authors a JOIN books b ON b.author_id = a.id
        GROUP BY a.id HAVING COUNT(*) >= 2          -- HAVING filters groups; WHERE filters rows
    """).fetchall()
    assert [r["name"] for r in prolific] == ["Orwell"]


def constraints_and_transactions():
    conn = connect()
    seed(conn)
    for bad_sql, args in [
        ("INSERT INTO authors (name) VALUES (?)", ("Orwell",)),  # UNIQUE
        ("INSERT INTO books (title, price, author_id) VALUES (?, ?, ?)", ("x", -1, 1)),  # CHECK
        ("INSERT INTO books (title, price, author_id) VALUES (?, ?, ?)", ("x", 1, 42)),  # FOREIGN KEY
        ("INSERT INTO books (price, author_id) VALUES (?, ?)", (1, 1)),  # NOT NULL title
    ]:
        try:
            conn.execute(bad_sql, args)
        except sqlite3.IntegrityError:
            pass
        else:
            raise AssertionError(f"the database should have refused: {bad_sql}")

    before = conn.execute("SELECT COUNT(*) FROM books").fetchone()[0]
    try:
        with conn:  # transaction: both inserts succeed together or not at all
            conn.execute("INSERT INTO books (title, price, author_id) VALUES ('ok', 1, 1)")
            conn.execute("INSERT INTO books (title, price, author_id) VALUES ('bad', -5, 1)")  # fails
    except sqlite3.IntegrityError:
        pass
    assert conn.execute("SELECT COUNT(*) FROM books").fetchone()[0] == before  # 'ok' was rolled back too

    conn.execute("DELETE FROM authors WHERE name = 'Orwell'")  # ON DELETE CASCADE removes his books
    assert conn.execute("SELECT COUNT(*) FROM books WHERE author_id = 1").fetchone()[0] == 0


def index_usage():
    conn = connect()
    plan = conn.execute("EXPLAIN QUERY PLAN SELECT * FROM books WHERE author_id = ?", (1,)).fetchall()
    assert any("idx_books_author" in row["detail"] for row in plan)  # uses the index, no full scan
    plan = conn.execute("EXPLAIN QUERY PLAN SELECT * FROM books WHERE title = ?", ("x",)).fetchall()
    assert any("SCAN" in row["detail"] for row in plan)  # no index on title: reads every row


EXERCISES = """
1. Add a `reviews` table (book_id, rating 1-5, text) with a CHECK on rating, then find the
   average rating per book and the books with no reviews at all.
2. Write BookRepo.search(title_contains, max_price, limit) that builds the WHERE clause
   dynamically but still uses ONLY `?` placeholders.
3. Implement pagination (LIMIT and OFFSET), then explain why keyset pagination
   (WHERE id > last_seen_id) is faster on big tables.
4. Move the schema into numbered migration scripts and a schema_version table.
5. Next step: rewrite BookRepo with SQLAlchemy and run it against PostgreSQL.
"""


def main():
    for section in (crud, sql_injection, joins_and_aggregates, constraints_and_transactions, index_usage):
        section()
        print(f"  ok  {section.__name__}")
    print("OK")


if __name__ == "__main__":
    main()
