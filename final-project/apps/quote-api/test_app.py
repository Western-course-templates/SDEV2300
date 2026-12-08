"""Tests for the Quote API."""

import pytest

from app import SEED, create_app


@pytest.fixture
def client(tmp_path):
    return create_app(str(tmp_path / "q.db")).test_client()


def test_health(client):
    assert client.get("/health").get_json()["status"] == "ok"


def test_seed_quotes_are_listed(client):
    assert len(client.get("/api/quotes").get_json()) == len(SEED)


def test_random_quote(client):
    quote = client.get("/api/quotes/random").get_json()
    assert (quote["text"], quote["author"]) in SEED


def test_add_and_get_quote(client):
    resp = client.post("/api/quotes", json={"text": "Keep going.", "author": "Anonymous"})
    assert resp.status_code == 201
    new_id = resp.get_json()["id"]
    assert client.get(f"/api/quotes/{new_id}").get_json()["author"] == "Anonymous"


@pytest.mark.parametrize(
    "bad", [{}, {"text": "", "author": "A"}, {"text": "x" * 501, "author": "A"}, {"text": "Hi"}]
)
def test_bad_quotes_rejected(client, bad):
    assert client.post("/api/quotes", json=bad).status_code == 400


def test_missing_quote(client):
    assert client.get("/api/quotes/999").status_code == 404


def test_home_page_is_accessible_html(client):
    page = client.get("/").get_data(as_text=True)
    assert '<html lang="en">' in page
    assert "<title>Quote of the Moment</title>" in page
    assert "<h1>" in page
