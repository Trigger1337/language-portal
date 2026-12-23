"""Локальный сервер сайта. Запуск: python3 server.py."""
import argparse
from contextlib import closing
import json
import mimetypes
import re
import sqlite3
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent

def connect(path):
    db = sqlite3.connect(path)
    db.execute("PRAGMA foreign_keys = ON")
    return db

def init_db(path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with closing(connect(path)) as db, db:
        db.executescript((ROOT / "schema.sql").read_text(encoding="utf-8"))

def validate(data, courses):
    errors = {}
    patterns = {
        "full_name": (r"[А-Яа-яЁё]+(?: +[А-Яа-яЁё]+)*", 160, "Введите ФИО кириллицей, используя только буквы и пробелы."),
        "phone": (r"\+7\([0-9]{3}\)-[0-9]{3}-[0-9]{2}-[0-9]{2}", 17, "Введите телефон в указанном формате."),
        "email": (r"[^\s@]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", 254, "Введите корректный email.")
    }
    values = {}
    for key, (pattern, limit, message) in patterns.items():
        value = data.get(key)
        value = value.strip() if isinstance(value, str) else ""
        if len(value) > limit or not re.fullmatch(pattern, value):
            errors[key] = message
        values[key] = value
    course = data.get("course")
    if not isinstance(course, str) or course not in courses:
        errors["course"] = "Выберите курс."
    values["course"] = course
    if data.get("consent") is not True:
        errors["consent"] = "Необходимо согласие."
    return errors, values

class Handler(BaseHTTPRequestHandler):
    def send_json(self, status, value):
        body = json.dumps(value, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/api/courses":
            with closing(connect(self.server.db_path)) as db, db:
                rows = db.execute("SELECT id, name FROM courses ORDER BY rowid").fetchall()
            self.send_json(200, [{"id": a, "name": b} for a,b in rows])
            return
        if path == "/":
            path = "/index.html"
        allowed = {"/index.html", "/courses.html", "/signup.html", "/style.css", "/app.js"}
        allowed.update("/assets/" + p.name for p in (ROOT / "assets").glob("*.svg"))
        if path not in allowed:
            self.send_error(404)
            return
        file = ROOT / path.lstrip("/")
        content = file.read_bytes()
        mime = mimetypes.guess_type(str(file))[0] or "application/octet-stream"
        self.send_response(200)
        self.send_header("Content-Type", mime + ("; charset=utf-8" if mime.startswith("text/") or mime in ["application/javascript", "image/svg+xml"] else ""))
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_POST(self):
        if urlsplit(self.path).path != "/api/applications":
            self.send_error(404)
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            if not 0 < length <= 8192:
                raise ValueError()
            data = json.loads(self.rfile.read(length).decode("utf-8"))
            if not isinstance(data, dict):
                raise ValueError()
        except (ValueError, UnicodeError):
            self.send_json(400, {"message":"Некорректный запрос."})
            return
        with closing(connect(self.server.db_path)) as db, db:
            courses = [row[0] for row in db.execute("SELECT id FROM courses")]
            errors, values = validate(data, courses)
            if errors:
                self.send_json(422, {"errors":errors, "message":"Проверьте поля."})
                return
            cursor = db.execute("INSERT INTO applications(full_name,phone,email,course_id,consent) VALUES (?,?,?,?,1)",
                                (values["full_name"], values["phone"], values["email"], values["course"]))
            application_id = cursor.lastrowid
        self.send_json(201, {"id": application_id})

def make_server(db_path, port=8000):
    init_db(db_path)
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    server.db_path = db_path
    return server

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--db", default=str(ROOT / "data" / "school.sqlite3"))
    args = parser.parse_args()
    with make_server(args.db, args.port) as httpd:
        print(f"Сайт: http://127.0.0.1:{httpd.server_port}", flush=True)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
