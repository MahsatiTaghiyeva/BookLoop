import pytest

from flask import g

from src.bookloop.models import (
    User,
    Book,
    Category,
    Listing,
)


@pytest.fixture
def protected_listing(database):
    seller = User(
        name="Seller",
        email="seller@example.com",
    )
    seller.set_password("TestPassword123")

    category = Category(name="Fantasy")

    database.session.add_all([seller, category])
    database.session.flush()

    book = Book(
        title="The Hobbit",
        author="Tolkien",
        category_id=category.id,
    )

    database.session.add(book)
    database.session.flush()

    listing = Listing(
        book_id=book.id,
        seller_id=seller.id,
        listing_type="for_exchange",
        condition="good",
        status="reserved",
    )

    database.session.add(listing)
    database.session.commit()

    return {
        "seller_id": seller.id,
        "listing_id": listing.id,
    }


def login_as(client, user_id):
    with client.session_transaction() as session:
        session.clear()
        session["_user_id"] = str(user_id)
        session["_fresh"] = True

    g.pop("_login_user", None)


@pytest.mark.parametrize(
    "status",
    ["reserved", "sold", "exchanged", "unavailable"],
)
@pytest.mark.parametrize(
    "method, action",
    [
        ("GET", "edit"),
        ("POST", "edit"),
        ("POST", "delete"),
    ],
)
def test_protected_listing(
    client,
    database,
    protected_listing,
    status,
    method,
    action,
):
    listing_id = protected_listing["listing_id"]

    listing = database.session.get(
        Listing,
        listing_id,
    )

    listing.status = status
    database.session.commit()

    login_as(
        client,
        protected_listing["seller_id"],
    )

    response = client.open(
        f"/listings/{listing_id}/{action}",
        method=method,
    )

    assert response.status_code == 409
    assert listing.status == status