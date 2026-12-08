"""SQLite storage for Mustang Events."""

import sqlite3
from contextlib import closing

SCHEMA = """
CREATE TABLE IF NOT EXISTS events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    date TEXT NOT NULL,
    location TEXT NOT NULL
)
"""


def connect(path):
    """Open a connection whose rows can be read like dictionaries."""
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(path):
    """Create the events table if it does not exist yet."""
    with closing(connect(path)) as conn, conn:
        conn.execute(SCHEMA)


def list_events(path):
    """Return every event as a dictionary, soonest first."""
    with closing(connect(path)) as conn:
        rows = conn.execute(
            "SELECT id, title, date, location FROM events ORDER BY date, id"
        ).fetchall()
    return [dict(row) for row in rows]


def add_event(path, title, date, location):
    """Insert an event and return it as a dictionary."""
    with closing(connect(path)) as conn, conn:
        cur = conn.execute(
            "INSERT INTO events (title, date, location) VALUES (?, ?, ?)", (title, date, location)
        )
        event_id = cur.lastrowid
    return {"id": event_id, "title": title, "date": date, "location": location}


def get_event(path, event_id):
    """Return one event as a dictionary, or None if it does not exist."""
    with closing(connect(path)) as conn:
        row = conn.execute(
            "SELECT id, title, date, location FROM events WHERE id = ?", (event_id,)
        ).fetchone()
    return dict(row) if row else None
