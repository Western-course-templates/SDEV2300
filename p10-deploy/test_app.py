"""Tests for Mustang Events."""

import pytest

from app import create_app

GOOD = {"title": "Hackathon", "date": "2027-04-10", "location": "Room 1302"}


@pytest.fixture
def client(tmp_path):
    app = create_app(str(tmp_path / "test.db"), env={})
    app.config["TESTING"] = True
    return app.test_client()


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"
    assert resp.get_json()["environment"] == "development"


def test_empty_list(client):
    assert client.get("/api/events").get_json() == []


def test_add_event(client):
    resp = client.post("/api/events", json=GOOD)
    assert resp.status_code == 201
    assert resp.get_json() == {"id": 1, **GOOD}


def test_added_event_is_listed(client):
    client.post("/api/events", json=GOOD)
    assert client.get("/api/events").get_json() == [{"id": 1, **GOOD}]


def test_events_sorted_by_date(client):
    client.post("/api/events", json={**GOOD, "title": "Later", "date": "2027-05-01"})
    client.post("/api/events", json={**GOOD, "title": "Sooner", "date": "2027-02-01"})
    titles = [e["title"] for e in client.get("/api/events").get_json()]
    assert titles == ["Sooner", "Later"]


def test_get_one_event(client):
    client.post("/api/events", json=GOOD)
    assert client.get("/api/events/1").get_json()["title"] == "Hackathon"


def test_missing_event_is_404(client):
    resp = client.get("/api/events/99")
    assert resp.status_code == 404
    assert "error" in resp.get_json()


def test_spaces_are_trimmed(client):
    resp = client.post("/api/events", json={**GOOD, "title": "  Hackathon  "})
    assert resp.get_json()["title"] == "Hackathon"


@pytest.mark.parametrize(
    "bad",
    [
        {**GOOD, "title": ""},
        {**GOOD, "title": "x" * 101},
        {**GOOD, "date": "April 10"},
        {**GOOD, "date": "2027-02-30"},
        {"title": "Hackathon", "date": "2027-04-10"},
        {**GOOD, "location": 42},
    ],
)
def test_bad_events_rejected(client, bad):
    resp = client.post("/api/events", json=bad)
    assert resp.status_code == 400
    assert "error" in resp.get_json()


def test_non_json_rejected(client):
    resp = client.post("/api/events", data="title=Hackathon")
    assert resp.status_code == 400


def test_home_page_lists_events(client):
    client.post("/api/events", json=GOOD)
    page = client.get("/").get_data(as_text=True)
    assert '<html lang="en">' in page
    assert "<h1>Mustang Events</h1>" in page
    assert "Hackathon" in page


def test_home_page_escapes_html(client):
    client.post("/api/events", json={**GOOD, "title": "<script>alert(1)</script>"})
    page = client.get("/").get_data(as_text=True)
    assert "<script>" not in page
