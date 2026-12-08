"""Quote API: store quotes and serve a random one."""

import os
import random
import sqlite3
from contextlib import closing

from flask import Flask, jsonify, render_template_string, request

VERSION = "0.1.0"
SEED = [
    ("Well done is better than well said.", "Benjamin Franklin"),
    ("It is never too late to be what you might have been.", "George Eliot"),
    ("The secret of getting ahead is getting started.", "Mark Twain"),
]
PAGE = """<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Quote of the Moment</title></head>
<body><main>
<h1>Quote of the Moment</h1>
{% if quote %}<figure><blockquote><p>{{ quote.text }}</p></blockquote>
<figcaption>{{ quote.author }}</figcaption></figure>{% else %}<p>No quotes yet.</p>{% endif %}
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
            "CREATE TABLE IF NOT EXISTS quotes "
            "(id INTEGER PRIMARY KEY AUTOINCREMENT, text TEXT NOT NULL, author TEXT NOT NULL)"
        )
        if conn.execute("SELECT COUNT(*) FROM quotes").fetchone()[0] == 0:
            conn.executemany("INSERT INTO quotes (text, author) VALUES (?, ?)", SEED)


def all_quotes(path):
    with closing(connect(path)) as conn:
        return [dict(r) for r in conn.execute("SELECT id, text, author FROM quotes ORDER BY id")]


def create_app(database=None):
    """Create the app. The database path comes from the argument or DATABASE_PATH."""
    app = Flask(__name__)
    path = database or os.environ.get("DATABASE_PATH", "quotes.db")
    init_db(path)

    @app.get("/")
    def index():
        quotes = all_quotes(path)
        return render_template_string(PAGE, quote=random.choice(quotes) if quotes else None)

    @app.get("/health")
    def health():
        return jsonify(status="ok", version=VERSION)

    @app.get("/api/quotes")
    def list_quotes():
        return jsonify(all_quotes(path))

    @app.get("/api/quotes/random")
    def random_quote():
        quotes = all_quotes(path)
        if not quotes:
            return jsonify(error="There are no quotes yet."), 404
        return jsonify(random.choice(quotes))

    @app.get("/api/quotes/<int:quote_id>")
    def get_quote(quote_id):
        match = [q for q in all_quotes(path) if q["id"] == quote_id]
        if not match:
            return jsonify(error="Quote not found."), 404
        return jsonify(match[0])

    @app.post("/api/quotes")
    def add_quote():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify(error="Send the quote as a JSON object."), 400
        text, author = data.get("text"), data.get("author")
        if not isinstance(text, str) or not text.strip() or len(text) > 500:
            return jsonify(error="'text' is required and must be 500 characters or fewer."), 400
        if not isinstance(author, str) or not author.strip():
            return jsonify(error="'author' is required."), 400
        with closing(connect(path)) as conn, conn:
            cur = conn.execute(
                "INSERT INTO quotes (text, author) VALUES (?, ?)", (text.strip(), author.strip())
            )
        return jsonify(id=cur.lastrowid, text=text.strip(), author=author.strip()), 201

    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
