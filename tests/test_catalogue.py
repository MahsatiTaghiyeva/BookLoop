import pytest

from flask import g

from src.bookloop.models import (
    User,
    Book,
    Category,
    Listing,
)


@pytest.fixture
def catalogue_data(database):
    admin = User(
        name="Admin",
        email="admin@example.com",
        role="admin",
    )

    user = User(
        name="Normal User",
        email="user@example.com",
        role="user",
    )

    admin.set_password("TestPassword123")
    user.set_password("TestPassword123")

    category = Category(name="Fantasy")

    database.session.add_all([
        admin, user, category
    ])
    database.session.flush()

    book = Book(
        title="The Hobbit",
        author="Tolkien",
        category_id=category.id,
    )

    database.session.add(book)
    database.session.commit()

    return {
        "admin": admin.id,
        "user": user.id,
        "category": category.id,
        "book": book.id,
    }


def login_as(client, user_id):
    with client.session_transaction() as session:
        session.clear()
        session["_user_id"] = str(user_id)
        session["_fresh"] = True

    g.pop("_login_user", None)


def test_admin_catalogue(client, catalogue_data):
    login_as(client, catalogue_data["admin"])

    response = client.get("/manage-catalogue")

    assert response.status_code == 200
    assert b"The Hobbit" in response.data


def test_normal_user_forbidden(client, catalogue_data):
    login_as(client, catalogue_data["user"])

    response = client.get("/manage-catalogue")

    assert response.status_code == 403


def test_anonymous_forbidden(client):
    response = client.get("/manage-catalogue")

    assert response.status_code == 401


def test_create_category(client, catalogue_data):
    login_as(client, catalogue_data["admin"])

    response = client.post(
        "/manage-catalogue/categories/create",
        data={
            "name": "Science",
            "description": "Science books",
        },
    )

    assert response.status_code == 302
    assert Category.query.filter_by(
        name="Science"
    ).first() is not None


def test_edit_category(client, catalogue_data):
    login_as(client, catalogue_data["admin"])

    category_id = catalogue_data["category"]

    response = client.post(
        f"/manage-catalogue/categories/{category_id}/edit",
        data={"name": "New Fantasy"},
    )

    assert response.status_code == 302
    assert Category.query.filter_by(
        name="New Fantasy"
    ).first() is not None


def test_duplicate_category(client, catalogue_data):
    login_as(client, catalogue_data["admin"])

    response = client.post(
        "/manage-catalogue/categories/create",
        data={"name": "Fantasy"},
    )

    assert response.status_code == 200
    assert Category.query.count() == 1


def test_create_book(client, catalogue_data):
    login_as(client, catalogue_data["admin"])

    response = client.post(
        "/manage-catalogue/books/create",
        data={
            "title": "New Book",
            "author": "Test Author",
            "category_id": catalogue_data["category"],
            "publication_year": "2020",
        },
    )

    assert response.status_code == 302
    assert Book.query.filter_by(
        title="New Book"
    ).first() is not None


def test_edit_book(client, catalogue_data):
    login_as(client, catalogue_data["admin"])

    book_id = catalogue_data["book"]

    response = client.post(
        f"/manage-catalogue/books/{book_id}/edit",
        data={
            "title": "Updated Book",
            "author": "Tolkien",
            "category_id": catalogue_data["category"],
        },
    )

    assert response.status_code == 302
    assert Book.query.filter_by(
        title="Updated Book"
    ).first() is not None


def test_invalid_book(client, catalogue_data):
    login_as(client, catalogue_data["admin"])

    response = client.post(
        "/manage-catalogue/books/create",
        data={
            "title": "",
            "author": "",
            "category_id": 9999,
        },
    )

    assert response.status_code == 200
    assert Book.query.count() == 1


def test_delete_book(client, catalogue_data):
    login_as(client, catalogue_data["admin"])

    response = client.post(
        f"/manage-catalogue/books/{catalogue_data['book']}/delete"
    )

    assert response.status_code == 302
    assert Book.query.count() == 0


def test_cannot_delete_used_category(
    client, catalogue_data
):
    login_as(client, catalogue_data["admin"])

    response = client.post(
        f"/manage-catalogue/categories/{catalogue_data['category']}/delete"
    )

    assert response.status_code == 409
    assert Category.query.count() == 1


def test_delete_unused_category(
    client, database, catalogue_data
):
    login_as(client, catalogue_data["admin"])

    category = Category(name="Unused")

    database.session.add(category)
    database.session.commit()

    response = client.post(
        f"/manage-catalogue/categories/{category.id}/delete"
    )

    assert response.status_code == 302
    assert Category.query.filter_by(
        name="Unused"
    ).first() is None


def test_cannot_delete_listed_book(
    client, database, catalogue_data
):
    login_as(client, catalogue_data["admin"])

    listing = Listing(
        book_id=catalogue_data["book"],
        seller_id=catalogue_data["user"],
        listing_type="for_exchange",
        condition="good",
        status="active",
    )

    database.session.add(listing)
    database.session.commit()

    response = client.post(
        f"/manage-catalogue/books/{catalogue_data['book']}/delete"
    )

    assert response.status_code == 409
    assert Book.query.count() == 1


def test_normal_user_cannot_create_category(
    client, catalogue_data
):
    login_as(client, catalogue_data["user"])

    response = client.post(
        "/manage-catalogue/categories/create",
        data={"name": "Unauthorized"},
    )

    assert response.status_code == 403
    assert Category.query.count() == 1


def test_delete_requires_post(client, catalogue_data):
    login_as(client, catalogue_data["admin"])

    response = client.get(
        f"/manage-catalogue/books/{catalogue_data['book']}/delete"
    )

    assert response.status_code == 405

def test_admin_catalogue_search(client, catalogue_data):
    login_as(client, catalogue_data["admin"])
    matches = client.get("/manage-catalogue", query_string={"q": "Fantasy"})
    assert b"The Hobbit" in matches.data
    assert b"1 linked book" in matches.data

    empty = client.get("/manage-catalogue", query_string={"q": "%"})
    assert b"The Hobbit" not in empty.data
    assert b"No books match your search." in empty.data


def test_invalid_edit_keeps_submitted_fields(client, database, catalogue_data):
    login_as(client, catalogue_data["admin"])
    response = client.post(
        f"/manage-catalogue/books/{catalogue_data['book']}/edit",
        data={
            "title": "My amended title",
            "author": "",
            "category_id": str(catalogue_data["category"]),
        },
    )
    assert response.status_code == 200
    assert b'value="My amended title"' in response.data
    assert b"Please enter valid book data." in response.data
    assert database.session.get(Book, catalogue_data["book"]).title == "The Hobbit"


def test_summary_is_saved_and_displayed_on_details(client, database, catalogue_data):
    login_as(client, catalogue_data["admin"])
    book_id = catalogue_data["book"]
    response = client.post(
        f"/manage-catalogue/books/{book_id}/edit",
        data={
            "title": "The Hobbit",
            "author": "Tolkien",
            "category_id": str(catalogue_data["category"]),
            "summary": "Bilbo joins a company of dwarves.",
        },
    )
    assert response.status_code == 302
    assert b"Bilbo joins a company of dwarves." in client.get(f"/books/{book_id}").data

    listing = Listing(
        book_id=book_id,
        seller_id=catalogue_data["user"],
        listing_type="for_exchange",
        condition="good",
        status="active",
        description="A copy with a worn cover.",
    )
    database.session.add(listing)
    database.session.commit()
    detail = client.get(f"/listings/{listing.id}")
    assert b"Bilbo joins a company of dwarves." in detail.data
    assert b"A copy with a worn cover." in detail.data
