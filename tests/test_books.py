import pytest

from src.bookloop.models import Book, Category


@pytest.fixture
def sample_books(database):
    classics = Category(name="Classics")
    fantasy = Category(name="Fantasy")

    database.session.add_all([classics, fantasy])
    database.session.flush()

    books = [
        Book(
            id=1,
            title="The Little Prince",
            author="Antoine de Saint-Exupéry",
            category_id=classics.id,
            isbn="9780156012195",
        ),
        Book(
            id=2,
            title="Harry Potter and the Philosopher's Stone",
            author="J.K. Rowling",
            category_id=fantasy.id,
            isbn="9780747532699",
        ),
        Book(
            id=3,
            title="The Hobbit",
            author="J.R.R. Tolkien",
            category_id=fantasy.id,
            isbn="9780261103344",
        ),
    ]

    database.session.add_all(books)
    database.session.commit()

    return {
        "classics_id": classics.id,
        "fantasy_id": fantasy.id,
    }


def test_explore_books(client, sample_books):
    response = client.get("/books")

    assert response.status_code == 200
    assert b"The Little Prince" in response.data
    assert b"The Hobbit" in response.data


def test_search_books_by_title(client, sample_books):
    response = client.get("/books?q=Hobbit")

    assert response.status_code == 200
    assert b"The Hobbit" in response.data
    assert b"The Little Prince" not in response.data


def test_search_books_by_author(client, sample_books):
    response = client.get("/books?q=Tolkien")

    assert response.status_code == 200
    assert b"The Hobbit" in response.data
    assert b"The Little Prince" not in response.data


def test_search_case_insensitive(client, sample_books):
    for query in ["harry", "HARRY", "HaRrY"]:
        response = client.get(f"/books?q={query}")

        assert response.status_code == 200
        assert b"Harry Potter" in response.data
        assert b"The Hobbit" not in response.data


def test_search_no_results(client, sample_books):
    response = client.get("/books?q=nonexistent")

    assert response.status_code == 200
    assert b"No books found." in response.data
    assert b"The Hobbit" not in response.data
    assert b"The Little Prince" not in response.data


def test_book_details(client, sample_books):
    response = client.get("/books/1")

    assert response.status_code == 200
    assert b"The Little Prince" in response.data


def test_book_not_found(client, sample_books):
    response = client.get("/books/999")

    assert response.status_code == 404


def test_search_books_by_isbn(client, sample_books):
    response = client.get("/books?q=9780261103344")

    assert response.status_code == 200
    assert b"The Hobbit" in response.data
    assert b"The Little Prince" not in response.data


def test_filter_books_by_category(client, sample_books):
    category_id = sample_books["fantasy_id"]

    response = client.get(
        f"/books?category={category_id}"
    )

    assert response.status_code == 200
    assert b"Harry Potter" in response.data
    assert b"The Hobbit" in response.data
    assert b"The Little Prince" not in response.data


def test_search_and_category_filter(client, sample_books):
    category_id = sample_books["fantasy_id"]

    response = client.get(
        f"/books?q=Hobbit&category={category_id}"
    )

    assert response.status_code == 200
    assert b"The Hobbit" in response.data
    assert b"Harry Potter" not in response.data
    assert b"The Little Prince" not in response.data


def test_empty_book_catalogue(client):
    response = client.get("/books")

    assert response.status_code == 200
    assert b"No books found." in response.data