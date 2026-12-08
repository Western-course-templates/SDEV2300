"""Mustang Events: a small web app and JSON API for campus events."""

import json
import logging
import os
from datetime import date

from flask import Flask, jsonify, render_template_string, request

import db

VERSION = "1.0.0"
MAX_TITLE = 100

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mustang Events</title>
</head>
<body>
<main>
<h1>Mustang Events</h1>
{% if events %}
<ul>
{% for e in events %}<li>{{ e.date }}: {{ e.title }} ({{ e.location }})</li>
{% endfor %}</ul>
{% else %}
<p>No events yet.</p>
{% endif %}
</main>
</body>
</html>
"""

log = logging.getLogger("mustang_events")


def validate_event(data):
    """Return (event_fields, None) if data is a valid event, or (None, error_message)."""
    if not isinstance(data, dict):
        return None, "Send the event as a JSON object."
    fields = {}
    for name in ("title", "date", "location"):
        value = data.get(name)
        if not isinstance(value, str) or not value.strip():
            return None, f"'{name}' is required."
        fields[name] = value.strip()
    if len(fields["title"]) > MAX_TITLE:
        return None, f"'title' must be {MAX_TITLE} characters or fewer."
    try:
        date.fromisoformat(fields["date"])
    except ValueError:
        return None, "'date' must look like YYYY-MM-DD."
    return fields, None


def create_app(database=None):
    """Create the Flask app. The database path comes from the argument or DATABASE_PATH."""
    app = Flask(__name__)
    app.config["DATABASE"] = database or os.environ.get("DATABASE_PATH", "events.db")
    db.init_db(app.config["DATABASE"])

    @app.get("/")
    def index():
        return render_template_string(PAGE, events=db.list_events(app.config["DATABASE"]))

    @app.get("/health")
    def health():
        return jsonify(status="ok", version=VERSION)

    @app.get("/api/events")
    def list_events():
        return jsonify(db.list_events(app.config["DATABASE"]))

    @app.post("/api/events")
    def add_event():
        fields, error = validate_event(request.get_json(silent=True))
        if error:
            log.warning("Rejected event: %s", error)
            return jsonify(error=error), 400
        event = db.add_event(app.config["DATABASE"], **fields)
        log.info("Added event %s", event["id"])
        return jsonify(event), 201

    @app.get("/api/events/<int:event_id>")
    def get_event(event_id):
        event = db.get_event(app.config["DATABASE"], event_id)
        if event is None:
            return jsonify(error="Event not found."), 404
        return jsonify(event)

    return app


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    create_app().run(host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
