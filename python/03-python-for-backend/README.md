# Track 3: Python for backend

You build up from raw HTTP to a secured, tested, documented API with a real database.

| # | Lesson | You learn |
|---|---|---|
| 1 | [01_http_and_rest_stdlib.py](01_http_and_rest_stdlib.py) | HTTP requests and responses, methods, status codes, REST rules. Starts a real server and calls it. Standard library only. |
| 2 | [02_sql_with_sqlite3.py](02_sql_with_sqlite3.py) | SQL, parameters (and SQL injection), constraints, joins, transactions, indexes, the repository pattern. Standard library only. |
| 3 | [03_fastapi_todo_api/](03_fastapi_todo_api/) | A first FastAPI project: routing, Pydantic validation, dependency injection, API-key auth, SQLite, environment config, 8 tests. |
| 4 | [04_passwords_tokens_and_api_security.py](04_passwords_tokens_and_api_security.py) | Password hashing, JWT built from scratch (and the attacks it must resist), authorization, rate limiting, the API security checklist. Standard library only. |
| 5 | [05_async_and_concurrency.py](05_async_and_concurrency.py) | `asyncio`, threads, the GIL, why blocking calls freeze a server, concurrency limits and timeouts. Standard library only. |
| 6 | [06_sqlalchemy_orm.py](06_sqlalchemy_orm.py) | SQLAlchemy 2 ORM on the same database as lesson 2, the session, transactions, the N+1 problem, migrations. Needs `pip install sqlalchemy`. |
| 7 | [07_capstone_reading_list_api/](07_capstone_reading_list_api/) | **Capstone:** register and log in with JWT, per-user data, roles, search, pagination, 26 tests. Everything above in one portfolio-ready project. |

## Run the projects

```bash
cd python/03-python-for-backend/07_capstone_reading_list_api
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q
uvicorn main:app --reload            # then open http://127.0.0.1:8000/docs
```

The Todo API in lesson 3 runs the same way from its own folder (`pip install -r requirements.txt`). Each project's README has curl examples.

## Why FastAPI first, and what about Flask and Django?

FastAPI turns type hints into validation and live API docs, which makes the "what is a request, what is validated, what is returned" ideas visible. The concepts carry over: **Flask** is a smaller, more manual toolkit with the same routing idea; **Django** is the batteries-included choice (ORM, admin, auth, migrations) when you want one framework to own the whole app.

## Suggested path

Lessons 1 and 2 (no installs) first. Then lesson 3 to see a framework. Lesson 4 (security) before you put anything real online, lesson 5 when you meet `async def`, lesson 6 when raw SQL starts to feel repetitive, and the capstone last, ideally after the **industry skills** track so you can write the tests as you go.

## Next steps

Alembic migrations, PostgreSQL, refresh tokens and OAuth2 login, background jobs (Celery or RQ) and caching (Redis), structured logging and metrics, containers (the capstone includes an untested Dockerfile to start from) and deploying to a host of your choice with CI running the tests.
