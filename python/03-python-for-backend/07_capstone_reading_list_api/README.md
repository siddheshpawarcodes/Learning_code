# Capstone: Reading List API

A complete, tested backend you can put in a portfolio. Users register, log in, and track the books they want to read, with search, filters and pagination. Read the code in this order: [db.py](db.py), [schemas.py](schemas.py), [security.py](security.py), [main.py](main.py), then [test_api.py](test_api.py).

## Run it

```bash
cd python/03-python-for-backend/07_capstone_reading_list_api
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q                                  # 26 tests
uvicorn main:app --reload                  # then open http://127.0.0.1:8000/docs
```

## The API

| Method and path | Needs login | What it does |
|---|---|---|
| `POST /auth/register` | no | Create an account (`email`, `password` of 8+ characters). 409 if the email exists. |
| `POST /auth/login` | no | Returns `{"access_token": "...", "token_type": "bearer"}` |
| `GET /me` | yes | The current user |
| `POST /books` | yes | Add a book (`title`, `author`, optional `pages`) |
| `GET /books` | yes | List YOUR books. Query: `status`, `q` (search), `limit` (1 to 100), `offset` |
| `GET /books/{id}` · `PATCH` · `DELETE` | yes | Read, update (`status`, `rating` 1 to 5, ...) or delete one of your books |
| `GET /admin/users` | admin | List all users |
| `GET /health` | no | Uptime check |

Try the whole flow:

```bash
curl -X POST localhost:8000/auth/register -H "Content-Type: application/json" -d '{"email":"asha@example.com","password":"correct horse battery"}'
TOKEN=$(curl -s -X POST localhost:8000/auth/login -H "Content-Type: application/json" -d '{"email":"asha@example.com","password":"correct horse battery"}' | python3 -c "import sys,json; print(json.load(sys.stdin)['access_token'])")
curl -X POST localhost:8000/books -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d '{"title":"Dune","author":"Frank Herbert","pages":412}'
curl "localhost:8000/books?q=dune" -H "Authorization: Bearer $TOKEN"
```

## Design decisions worth being able to explain in an interview

- **Passwords** are stored as salted PBKDF2 hashes and are never returned by any schema.
- **Login errors are identical** for a wrong password and an unknown email, and a fake hash is computed for unknown emails, so neither the message nor the response time reveals which emails have accounts.
- **Ownership is enforced in the query** (`WHERE owner_id = <token's user>`), and other people's books return **404, not 403**, so ids cannot be probed. The owner is never taken from the request body.
- **`BookUpdate` lists the editable fields**, which prevents mass assignment (a client cannot set `owner_id` or `id`).
- **The database enforces rules too:** a `UNIQUE` email catches the race when two sign-ups arrive together.
- **Tokens** are short-lived JWTs (30 minutes) with the algorithm pinned on decode. In production the app refuses to start without `SECRET_KEY`.
- **JSON login** keeps the example small. The standard alternative is OAuth2's form-based `/token` endpoint (`OAuth2PasswordBearer`), which also makes the `/docs` page's Authorize button work.
- **`create_all`** builds the tables for development. Real deployments use Alembic migrations.
- **Sync SQLAlchemy in plain `def` endpoints:** FastAPI runs them in a thread pool, which is correct for a blocking driver (lesson 5).

## Configuration (environment variables)

See [.env.example](.env.example): `SECRET_KEY`, `APP_ENV`, `DATABASE_URL`, `ADMIN_EMAIL`, `PASSWORD_HASH_ITERATIONS`.

## Before you deploy

- [ ] `APP_ENV=production` and a real random `SECRET_KEY` set on the platform (never in Git).
- [ ] PostgreSQL instead of SQLite (container filesystems are wiped on redeploy) and Alembic migrations.
- [ ] HTTPS in front of the app, CORS limited to your real front-end origin, rate limiting on `/auth/login`.
- [ ] The [Dockerfile](Dockerfile) is an untested starting point. Build it and run the tests in CI before trusting it.

## Extend it (pick three and show them in your portfolio)

1. **Alembic migrations:** add `started_at` and `finished_at` columns with a proper migration.
2. **Refresh tokens** with revocation, and a logout endpoint.
3. **Rate limiting:** apply the `TokenBucket` from lesson 4 to `/auth/login`, per IP, with a test.
4. **PostgreSQL** with `docker compose`, and a test run against it in CI.
5. **Reading stats:** `GET /stats` (books per status, average rating) using `func.count` and `func.avg`.
6. **Async version** with `async def` endpoints and an async driver, with a load test comparing both.
7. **A small front-end** (plain HTML and `fetch`, or React) that logs in and lists books.
