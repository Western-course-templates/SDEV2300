"""Link Shortener: turn long URLs into short codes and count the visits."""

import os
import secrets
import sqlite3
import string
from contextlib import closing
from urllib.parse import urlparse

from flask import Flask, jsonify, redirect, render_template_string, request

VERSION = "0.1.0"
ALPHABET = string.ascii_letters + string.digits
CODE_LENGTH = 6
PAGE = """<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Link Shortener</title></head>
<body><main>
<h1>Link Shortener</h1>
<p>Create a short link by sending a POST request to /api/links with JSON such as
{"url": "https://www.westernwyoming.edu/"}.</p>
<p>Links created so far: {{ count }}</p>
</main></body>
</html>
"""


def connect(path):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(path):
    with closing(connect(path)) as conn, conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS links "
            "(code TEXT PRIMARY KEY, url TEXT NOT NULL, hits INTEGER NOT NULL DEFAULT 0)"
        )


def find(path, code):
    with closing(connect(path)) as conn:
        row = conn.execute("SELECT code, url, hits FROM links WHERE code = ?", (code,)).fetchone()
    return dict(row) if row else None


def valid_url(url):
    if not isinstance(url, str) or len(url) > 2000:
        return False
    parts = urlparse(url)
    return parts.scheme in ("http", "https") and bool(parts.netloc)


def create_app(database=None):
    """Create the app. The database path comes from the argument or DATABASE_PATH."""
    app = Flask(__name__)
    path = database or os.environ.get("DATABASE_PATH", "links.db")
    init_db(path)

    @app.get("/")
    def index():
        with closing(connect(path)) as conn:
            count = conn.execute("SELECT COUNT(*) FROM links").fetchone()[0]
        return render_template_string(PAGE, count=count)

    @app.get("/health")
    def health():
        return jsonify(status="ok", version=VERSION)

    @app.post("/api/links")
    def create_link():
        data = request.get_json(silent=True)
        url = data.get("url") if isinstance(data, dict) else None
        if not valid_url(url):
            return jsonify(error="'url' must be a full http or https address."), 400
        code = "".join(secrets.choice(ALPHABET) for _ in range(CODE_LENGTH))
        with closing(connect(path)) as conn, conn:
            conn.execute("INSERT INTO links (code, url) VALUES (?, ?)", (code, url))
        return jsonify(code=code, url=url, hits=0), 201

    @app.get("/api/links/<code>")
    def link_stats(code):
        link = find(path, code)
        if link is None:
            return jsonify(error="Link not found."), 404
        return jsonify(link)

    @app.get("/<code>")
    def follow(code):
        link = find(path, code)
        if link is None:
            return jsonify(error="Link not found."), 404
        with closing(connect(path)) as conn, conn:
            conn.execute("UPDATE links SET hits = hits + 1 WHERE code = ?", (code,))
        return redirect(link["url"], code=302)

    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
