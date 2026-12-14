"""
PYTHON FOR BACKEND 1: how HTTP and REST really work (standard library only, no installs)

Run it:   python3 01_http_and_rest_stdlib.py

This file starts a real web server on your machine (random free port, stopped at the end),
calls it with real HTTP requests, and asserts on the responses. Frameworks like FastAPI,
Flask and Django do exactly this for you, with far more safety and convenience. Seeing the
raw version once makes every framework feature make sense.

AN HTTP EXCHANGE
  request :  METHOD /path HTTP/1.1  +  headers  +  optional body (usually JSON)
  response:  status code            +  headers  +  optional body

METHODS (what you want to do)            STATUS CODES (what happened)
  GET     read, never changes data         200 OK            201 Created        204 No Content
  POST    create a new thing               400 Bad Request   401 Unauthorized   403 Forbidden
  PUT     replace a thing completely       404 Not Found     409 Conflict       422 Unprocessable
  PATCH   change part of a thing           500 Server Error (your bug, never the client's)
  DELETE  remove a thing

REST IN FIVE RULES
  1. URLs name THINGS (nouns, plural):   /notes and /notes/3   not   /getNote?id=3
  2. The METHOD is the verb:             DELETE /notes/3
  3. Use the right status code, and always return JSON errors the client can parse.
  4. Stateless: every request carries everything the server needs (e.g. an auth header).
  5. GET must be safe to repeat; PUT and DELETE should be idempotent (same result if repeated).
"""
import json
import threading
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class NoteStore:
    """In-memory storage. Real services use a database (next lesson)."""

    def __init__(self):
        self.notes, self.next_id, self.lock = {}, 1, threading.Lock()

    def create(self, title):
        with self.lock:  # several request threads may arrive at once
            note = {"id": self.next_id, "title": title}
            self.notes[self.next_id] = note
            self.next_id += 1
            return note


def make_handler(store):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):  # keep test output quiet
            pass

        def send_json(self, status, payload=None):
            body = b"" if payload is None else json.dumps(payload).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def read_body(self):
            length = int(self.headers.get("Content-Length", 0))
            try:
                data = json.loads(self.rfile.read(length) or b"null")
            except json.JSONDecodeError:
                return None
            return data if isinstance(data, dict) else None

        def route(self):  # returns ("notes", None) or ("notes", 3) or (None, None)
            parts = self.path.strip("/").split("/")
            if parts == ["notes"]:
                return "notes", None
            if len(parts) == 2 and parts[0] == "notes" and parts[1].isdigit():
                return "notes", int(parts[1])
            return None, None

        def valid_title(self, body):
            title = body.get("title") if body else None
            return title if isinstance(title, str) and title.strip() else None

        def do_GET(self):
            name, note_id = self.route()
            if name is None:
                return self.send_json(404, {"error": "no such route"})
            if note_id is None:
                return self.send_json(200, list(store.notes.values()))
            note = store.notes.get(note_id)
            return self.send_json(200, note) if note else self.send_json(404, {"error": "note not found"})

        def do_POST(self):
            name, note_id = self.route()
            if name is None or note_id is not None:
                return self.send_json(404, {"error": "no such route"})
            title = self.valid_title(self.read_body())
            if title is None:
                return self.send_json(400, {"error": "body must be JSON with a non-empty 'title'"})
            return self.send_json(201, store.create(title))

        def do_PUT(self):
            name, note_id = self.route()
            if note_id is None:
                return self.send_json(404, {"error": "no such route"})
            if note_id not in store.notes:
                return self.send_json(404, {"error": "note not found"})
            title = self.valid_title(self.read_body())
            if title is None:
                return self.send_json(400, {"error": "body must be JSON with a non-empty 'title'"})
            store.notes[note_id]["title"] = title
            return self.send_json(200, store.notes[note_id])

        def do_DELETE(self):
            name, note_id = self.route()
            if note_id is None or note_id not in store.notes:
                return self.send_json(404, {"error": "note not found"})
            del store.notes[note_id]
            return self.send_json(204)

    return Handler


def call(base, method, path, payload=None, raw=None):
    """A tiny HTTP client: returns (status_code, parsed_json_or_None)."""
    data = raw if raw is not None else (None if payload is None else json.dumps(payload).encode())
    request = urllib.request.Request(base + path, data=data, method=method,
                                     headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request) as resp:
            body = resp.read()
            return resp.status, (json.loads(body) if body else None)
    except urllib.error.HTTPError as err:  # urllib raises for 4xx/5xx; we want to inspect them
        body = err.read()
        return err.code, (json.loads(body) if body else None)


def test_all():
    server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(NoteStore()))  # port 0 = any free port
    base = f"http://127.0.0.1:{server.server_address[1]}"
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        assert call(base, "GET", "/notes") == (200, [])
        status, note = call(base, "POST", "/notes", {"title": "buy milk"})
        assert status == 201 and note == {"id": 1, "title": "buy milk"}
        assert call(base, "GET", "/notes/1") == (200, {"id": 1, "title": "buy milk"})
        assert call(base, "PUT", "/notes/1", {"title": "buy oat milk"}) == (200, {"id": 1, "title": "buy oat milk"})
        assert call(base, "POST", "/notes", {"title": "  "})[0] == 400  # validation
        assert call(base, "POST", "/notes", raw=b"{not json")[0] == 400  # malformed JSON
        assert call(base, "GET", "/notes/99")[0] == 404
        assert call(base, "GET", "/nothing")[0] == 404
        assert call(base, "DELETE", "/notes/1") == (204, None)
        assert call(base, "DELETE", "/notes/1")[0] == 404  # already gone
        assert call(base, "GET", "/notes") == (200, [])
    finally:
        server.shutdown()
        server.server_close()


EXERCISES = """
1. Add PATCH /notes/<id> that changes only the fields you send.
2. Add a query string: GET /notes?contains=milk (use urllib.parse.urlparse and parse_qs).
3. Return 405 Method Not Allowed (with an Allow header) for unsupported methods.
4. Add a simple API-key check: reject requests without an X-API-Key header with 401.
5. Persist notes to a JSON file so they survive a restart (then read lesson 2).
"""

if __name__ == "__main__":
    test_all()
    print("OK")
