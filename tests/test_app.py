def test_application_starts(client):
    response = client.get("/")

    assert response.status_code == 200


def test_homepage_contains_bookloop(client):
    response = client.get("/")

    assert b"BookLoop" in response.data


def test_greeting_route(client):
    response = client.get("/greet/Mahsati")

    assert response.status_code == 200
    assert b"Hello, Mahsati!" in response.data


def test_greeting_route_with_different_name(client):
    response = client.get("/greet/Alex")

    assert response.status_code == 200
    assert b"Hello, Alex!" in response.data


def test_unknown_route_returns_404(client):
    response = client.get("/this-page-does-not-exist")

    assert response.status_code == 404



def test_oversized_request_is_rejected(client):
    response = client.post(
        "/auth/login",
        data=b"x=" + b"x" * (6 * 1024 * 1024 + 1),
        content_type="application/x-www-form-urlencoded",
    )

    assert response.status_code == 413


def test_home_carousel_links_to_the_catalogue_book(client, database):
    from src.bookloop.models import Book, Category

    book = Book(
        title="The Little Prince",
        author="Antoine de Saint-Exupery",
        isbn="9780156012195",
        category=Category(name="Classics"),
    )
    database.session.add(book)
    database.session.commit()

    page = client.get("/")
    assert page.status_code == 200
    assert f'href="/books/{book.id}"'.encode() in page.data
    assert b'aria-label="Open The Little Prince"' in page.data
    assert b'aria-label="Next book"' not in page.data


def test_home_shows_reader_categories_without_listings(client, database):
    from src.bookloop.models import Category
    from src.bookloop.services.reader_categories import READER_CATEGORIES, ensure_reader_categories

    database.session.add(Category(name="Mathematics"))
    ensure_reader_categories(database.session)
    database.session.flush()
    ensure_reader_categories(database.session)
    database.session.commit()

    assert Category.query.count() == len(READER_CATEGORIES) + 1
    content = client.get("/").data
    assert content.count(b'data-category-id=') == len(READER_CATEGORIES)
    assert b"Personal Development" in content
    assert b"Mathematics" not in content


def test_custom_404_page(client):
    response = client.get("/this-page-does-not-exist")
    assert response.status_code == 404
    assert b"Page not found" in response.data
    assert b"Back to home" in response.data


def test_custom_500_page(app, client):
    with app.test_request_context():
        response = app.handle_http_exception(
            __import__("werkzeug.exceptions", fromlist=["InternalServerError"])
            .InternalServerError()
        )
        html, status = response
        assert status == 500
        assert "Something went wrong" in html
