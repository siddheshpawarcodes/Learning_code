"""
PYTHON FOR BACKEND 3: a real REST API with FastAPI, Pydantic, SQLite, auth and tests

Install:  pip install -r requirements.txt        (use a virtual environment: see ../README.md)
Run:      uvicorn main:app --reload             then open http://127.0.0.1:8000/docs
Test:     pytest -q

WHAT FASTAPI DOES FOR YOU (compared with lesson 1)
  - Routing:     @app.get("/todos/{todo_id}") connects a URL + method to a function.
  - Validation:  the TYPE HINTS on parameters are the validation. `todo_id: int` rejects "abc"
                 with a 422 before your code runs. Pydantic models validate JSON bodies.
  - Docs:        a live, clickable OpenAPI page at /docs, generated from the same hints.
  - Dependencies: Depends(...) injects a database connection or an auth check into endpoints,
                 and tests can swap them out.

Configuration comes from ENVIRONMENT VARIABLES (never hard-code secrets):
  TODO_DB   path of the SQLite file     (default: todo.db)
  API_KEY   key required to change data (default: dev-key  <-- change it for any real use)
"""
import os
import sqlite3
from typing import Iterator, List, Optional

from fastapi import Depends, FastAPI, Header, HTTPException, Query, Response
from pydantic import BaseModel, Field

app = FastAPI(title="Todo API", version="1.0.0")


# ---- schemas (what goes in and out as JSON) -----------------------------------------------
class TodoCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)


class TodoUpdate(BaseModel):  # every field optional: PATCH changes only what you send
    title: Optional[str] = Field(default=None, min_length=1, max_length=100)
    done: Optional[bool] = None


class Todo(BaseModel):
    id: int
    title: str
    done: bool


# ---- dependencies --------------------------------------------------------------------------
def get_db() -> Iterator[sqlite3.Connection]:
    # check_same_thread=False: FastAPI may run the dependency and the endpoint on different
    # worker threads. Each request still gets its OWN connection, so this is safe.
    conn = sqlite3.connect(os.environ.get("TODO_DB", "todo.db"), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute(
        "CREATE TABLE IF NOT EXISTS todos ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, done INTEGER NOT NULL DEFAULT 0)"
    )
    try:
        yield conn
    finally:
        conn.close()  # runs after the response is sent, even if the endpoint raised


def require_api_key(x_api_key: Optional[str] = Header(default=None)) -> None:
    """Reads the `X-API-Key` header. Real systems use OAuth2/JWT, but the structure is the same."""
    if x_api_key != os.environ.get("API_KEY", "dev-key"):
        raise HTTPException(status_code=401, detail="Missing or invalid X-API-Key header")


def to_todo(row: sqlite3.Row) -> Todo:
    return Todo(id=row["id"], title=row["title"], done=bool(row["done"]))


# ---- endpoints -----------------------------------------------------------------------------
@app.get("/health")
def health() -> dict:
    return {"status": "ok"}  # load balancers and uptime checks call this


@app.post("/todos", response_model=Todo, status_code=201, dependencies=[Depends(require_api_key)])
def create_todo(body: TodoCreate, db: sqlite3.Connection = Depends(get_db)):
    cur = db.execute("INSERT INTO todos (title) VALUES (?)", (body.title,))
    db.commit()
    return Todo(id=cur.lastrowid, title=body.title, done=False)


@app.get("/todos", response_model=List[Todo])
def list_todos(
    done: Optional[bool] = None,  # /todos?done=true
    limit: int = Query(50, ge=1, le=200),  # /todos?limit=10, must be 1..200
    db: sqlite3.Connection = Depends(get_db),
):
    sql, params = "SELECT * FROM todos", []
    if done is not None:
        sql += " WHERE done = ?"
        params.append(int(done))
    sql += " ORDER BY id LIMIT ?"
    params.append(limit)
    return [to_todo(row) for row in db.execute(sql, params)]


@app.get("/todos/{todo_id}", response_model=Todo)
def get_todo(todo_id: int, db: sqlite3.Connection = Depends(get_db)):
    row = db.execute("SELECT * FROM todos WHERE id = ?", (todo_id,)).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return to_todo(row)


@app.patch("/todos/{todo_id}", response_model=Todo, dependencies=[Depends(require_api_key)])
def update_todo(todo_id: int, body: TodoUpdate, db: sqlite3.Connection = Depends(get_db)):
    current = get_todo(todo_id, db)  # reuse the lookup; it raises the 404 for us
    # exclude_unset = only fields the client actually sent; explicit nulls are ignored
    changes = {k: v for k, v in body.model_dump(exclude_unset=True).items() if v is not None}
    title, done = changes.get("title", current.title), changes.get("done", current.done)
    db.execute("UPDATE todos SET title = ?, done = ? WHERE id = ?", (title, int(done), todo_id))
    db.commit()
    return Todo(id=todo_id, title=title, done=done)


@app.delete("/todos/{todo_id}", status_code=204, dependencies=[Depends(require_api_key)])
def delete_todo(todo_id: int, db: sqlite3.Connection = Depends(get_db)):
    cur = db.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
    db.commit()
    if cur.rowcount == 0:
        raise HTTPException(status_code=404, detail="Todo not found")
    return Response(status_code=204)  # 204 means "success, no body"
