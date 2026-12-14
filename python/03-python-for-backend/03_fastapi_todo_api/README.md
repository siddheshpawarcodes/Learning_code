# FastAPI Todo API (project)

Your first framework project: a small REST API with validation, a database, a simple API-key check and tests. It is the step between the standard-library lessons (HTTP, SQL) and the [capstone](../07_capstone_reading_list_api/README.md).

This project does not run in the browser. It needs a few installed libraries and a terminal.

## Files

| File | What it is |
|---|---|
| [main.py](main.py) | The whole API: routes, Pydantic models, a SQLite connection, the API-key dependency. Read the long comment at the top first. |
| [test_main.py](test_main.py) | 8 tests that call the API in-process and swap the database for a temporary one. |
| [requirements.txt](requirements.txt) | The libraries it needs. |

## Run it

```bash
cd python/03-python-for-backend/03_fastapi_todo_api
python3 -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -q                                              # 8 passed
uvicorn main:app --reload                              # then open http://127.0.0.1:8000/docs
```

## Try it with curl

Reading is open; changing data needs the `X-API-Key` header (the default key is `dev-key`; set `API_KEY` to change it).

```bash
curl -s -X POST localhost:8000/todos \
  -H 'X-API-Key: dev-key' -H 'Content-Type: application/json' \
  -d '{"title": "learn FastAPI"}'
curl -s localhost:8000/todos
curl -s -X PATCH localhost:8000/todos/1 \
  -H 'X-API-Key: dev-key' -H 'Content-Type: application/json' -d '{"done": true}'
curl -s -i -X DELETE localhost:8000/todos/1            # 401: no key, nothing deleted
```

## What to notice

- The **type hints are the validation**: `todo_id: int` rejects `abc` with a 422 before your code runs.
- `Depends(...)` injects the database connection and the key check, which is also how the tests replace the database.
- Settings come from **environment variables** (`TODO_DB`, `API_KEY`), never from the code.
- Real systems use OAuth2 or JWT instead of one shared key. The capstone does exactly that.

**Next:** [security lesson](../04_passwords_tokens_and_api_security.py), then the [capstone](../07_capstone_reading_list_api/README.md).
