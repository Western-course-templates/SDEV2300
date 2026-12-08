"""Tests for the Link Shortener."""

import pytest

from app import CODE_LENGTH, create_app

URL = "https://www.westernwyoming.edu/"


@pytest.fixture
def client(tmp_path):
    return create_app(str(tmp_path / "l.db")).test_client()


def test_health(client):
    assert client.get("/health").get_json()["status"] == "ok"


def test_create_link(client):
    resp = client.post("/api/links", json={"url": URL})
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["url"] == URL and data["hits"] == 0 and len(data["code"]) == CODE_LENGTH


def test_follow_link_redirects_and_counts(client):
    code = client.post("/api/links", json={"url": URL}).get_json()["code"]
    resp = client.get(f"/{code}")
    assert resp.status_code == 302 and resp.headers["Location"] == URL
    client.get(f"/{code}")
    assert client.get(f"/api/links/{code}").get_json()["hits"] == 2


@pytest.mark.parametrize(
    "bad", [{}, {"url": "not a url"}, {"url": "ftp://x.org/f"}, {"url": "https://"}, {"url": 5}]
)
def test_bad_urls_rejected(client, bad):
    assert client.post("/api/links", json=bad).status_code == 400


def test_unknown_code(client):
    assert client.get("/nope12").status_code == 404
    assert client.get("/api/links/nope12").status_code == 404


def test_home_page_is_accessible_html(client):
    page = client.get("/").get_data(as_text=True)
    assert '<html lang="en">' in page
    assert "<title>Link Shortener</title>" in page
