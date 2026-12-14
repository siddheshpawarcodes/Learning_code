# Track 3: Python for backend

You build up from raw HTTP to a tested, documented API.

| # | Lesson | You learn |
|---|---|---|
| 1 | [01_http_and_rest_stdlib.py](01_http_and_rest_stdlib.py) | HTTP requests and responses, methods, status codes, REST rules. Starts a real server and calls it. Standard library only. |
| 2 | [02_sql_with_sqlite3.py](02_sql_with_sqlite3.py) | SQL, parameters (and SQL injection), constraints, joins, transactions, indexes, the repository pattern. Standard library only. |
| 3 | [03_fastapi_todo_api/](03_fastapi_todo_api/) | A real FastAPI project: routing, Pydantic validation, dependency injection, API-key auth, SQLite, environment config, 8 tests. |

## Run the API

```bash
cd python/03-python-for-backend/03_fastapi_todo_api
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload            # then open http://127.0.0.1:8000/docs
pytest -q
```

Try it with curl (the default key is `dev-key`; set `API_KEY` to change it):

```bash
curl -X POST http://127.0.0.1:8000/todos -H "X-API-Key: dev-key" -H "Content-Type: application/json" -d '{"title": "learn FastAPI"}'
curl http://127.0.0.1:8000/todos
curl -X PATCH http://127.0.0.1:8000/todos/1 -H "X-API-Key: dev-key" -H "Content-Type: application/json" -d '{"done": true}'
```

## Why FastAPI first, and what about Flask and Django?

FastAPI turns type hints into validation and live API docs, which makes the "what is a request, what is validated, what is returned" ideas visible. The concepts carry over: **Flask** is a smaller, more manual toolkit with the same routing idea; **Django** is the batteries-included choice (ORM, admin, auth, migrations) when you want one framework to own the whole app.

## Before you put anything on the internet

- [ ] Secrets and settings come from environment variables, never from code or git.
- [ ] Replace the demo API key with real authentication (OAuth2 / JWT, or your platform's identity service) and hash any passwords (never store them as text).
- [ ] Use PostgreSQL (or similar) instead of a local SQLite file, with migrations (Alembic).
- [ ] Serve over HTTPS, set CORS deliberately, add rate limiting and request logging.
- [ ] Keep the `/health` endpoint for uptime checks and run the tests in CI.

A minimal container recipe (not built or tested here, so check it against your platform's docs):

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## Next steps

SQLAlchemy and Alembic (ORM and migrations), `async def` endpoints and `httpx.AsyncClient`, JWT login (`/token` with OAuth2PasswordBearer), pagination and filtering, background tasks, caching with Redis, and deploying the container to a host of your choice.
