from io import BytesIO
import json
from urllib.error import URLError

from src.bookloop.models import Book, Category
from src.bookloop.services import open_library


def test_catalogue_paginates_and_retains_order(app, client, database):
    with app.app_context():
        category = Category(name="Literature")
        database.session.add(category)
        for number in range(18):
            database.session.add(
                Book(title=f"Story {number:02}", author="Author", category=category)
            )
        database.session.commit()
        category_id = category.id

    response = client.get(f"/books?q=Story&category={category_id}&sort=newest")
    assert response.status_code == 200
    assert b"Story 17" in response.data
    assert b"Story 00" not in response.data
    assert b"Page 1 of 2" in response.data
    response = client.get(f"/books?q=Story&category={category_id}&sort=newest&page=2")
    assert b"Story 00" in response.data
    assert b"Story 17" not in response.data


def test_open_library_search_is_discovery_only(app, client, monkeypatch):
    def get_response(request, timeout):
        assert "q=Some+Book" in request.full_url
        assert timeout == 4
        return BytesIO(json.dumps({
            "docs": [
                {"key": "/works/OL8W", "title": "Some Book", "author_name": ["A Reader"]},
                {"key": "OL8W", "title": "Duplicate"},
                {"key": "https://invalid.example", "title": "Unexpected key"},
            ]
        }).encode())

    monkeypatch.setattr(open_library, "urlopen", get_response)
    response = client.get("/books/open-library?q=Some+Book")
    assert response.status_code == 200
    assert b"https://openlibrary.org/works/OL8W" in response.data
    assert b"images/default-book.svg" in response.data
    assert b"Duplicate" not in response.data
    assert b"Review for catalogue" not in response.data
    with app.app_context():
        assert Book.query.count() == 0


def test_open_library_outage_keeps_local_catalogue_available(client, monkeypatch):
    def offline(*args, **kwargs):
        raise URLError("offline")

    monkeypatch.setattr(open_library, "urlopen", offline)
    response = client.get("/books/open-library?q=offline")
    assert response.status_code == 200
    assert b"Open Library is temporarily unavailable." in response.data
    assert client.get("/books").status_code == 200
