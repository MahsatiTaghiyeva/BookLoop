from decimal import Decimal

import pytest
from flask import g

from src.bookloop.models import (
    User,
    Book,
    Category,
    Listing,
    Favorite,
)


@pytest.fixture
def favorite_data(database):
    category = Category(name="Fantasy")

    seller = User(
        name="Seller",
        email="seller@example.com",
    )

    buyer = User(
        name="Buyer",
        email="buyer@example.com",
    )

    seller.set_password("TestPassword123")
    buyer.set_password("TestPassword123")

    database.session.add_all([
        category, seller, buyer
    ])
    database.session.flush()

    book = Book(
        title="The Hobbit",
        author="J.R.R. Tolkien",
        category_id=category.id,
    )

    database.session.add(book)
    database.session.flush()

    listing = Listing(
        book_id=book.id,
        seller_id=seller.id,
        listing_type="for_sale",
        condition="good",
        price=Decimal("10.00"),
        status="active",
    )

    database.session.add(listing)
    database.session.commit()

    return {
        "seller_id": seller.id,
        "buyer_id": buyer.id,
        "listing_id": listing.id,
    }


def login_as(client, user_id):
    with client.session_transaction() as session:
        session.clear()
        session["_user_id"] = str(user_id)
        session["_fresh"] = True

    g.pop("_login_user", None)


def add_favorite(client, listing_id):
    return client.post(
        f"/listings/{listing_id}/favorite"
    )


def test_add_favorite(client, favorite_data):
    login_as(client, favorite_data["buyer_id"])

    response = add_favorite(
        client,
        favorite_data["listing_id"],
    )

    assert response.status_code == 302

    favorite = Favorite.query.first()

    assert favorite is not None
    assert favorite.user_id == favorite_data["buyer_id"]
    assert favorite.listing_id == favorite_data["listing_id"]


def test_duplicate_favorite(client, favorite_data):
    login_as(client, favorite_data["buyer_id"])

    for _ in range(2):
        response = add_favorite(
            client,
            favorite_data["listing_id"],
        )

        assert response.status_code == 302

    assert Favorite.query.count() == 1


def test_remove_favorite(client, favorite_data):
    login_as(client, favorite_data["buyer_id"])

    listing_id = favorite_data["listing_id"]

    add_favorite(client, listing_id)

    response = client.post(
        f"/listings/{listing_id}/favorite/remove"
    )

    assert response.status_code == 302
    assert Favorite.query.count() == 0


def test_my_favorites(client, favorite_data):
    login_as(client, favorite_data["buyer_id"])

    add_favorite(
        client,
        favorite_data["listing_id"],
    )

    response = client.get("/my-favorites")

    assert response.status_code == 200
    assert b"The Hobbit" in response.data


def test_empty_favorites(client, favorite_data):
    login_as(client, favorite_data["buyer_id"])

    response = client.get("/my-favorites")

    assert response.status_code == 200
    assert b"No favorites found." in response.data


def test_favorites_are_private(client, favorite_data):
    login_as(client, favorite_data["buyer_id"])

    add_favorite(
        client,
        favorite_data["listing_id"],
    )

    login_as(client, favorite_data["seller_id"])

    response = client.get("/my-favorites")

    assert response.status_code == 200
    assert b"The Hobbit" not in response.data


def test_cannot_remove_other_users_favorite(
    client, favorite_data
):
    login_as(client, favorite_data["buyer_id"])

    listing_id = favorite_data["listing_id"]

    add_favorite(client, listing_id)

    login_as(client, favorite_data["seller_id"])

    response = client.post(
        f"/listings/{listing_id}/favorite/remove"
    )

    assert response.status_code == 404
    assert Favorite.query.count() == 1


@pytest.mark.parametrize(
    "method, endpoint",
    [
        ("GET", "/my-favorites"),
        ("POST", "/listings/1/favorite"),
        ("POST", "/listings/1/favorite/remove"),
    ],
)
def test_anonymous_protection(
    client, favorite_data, method, endpoint
):
    response = client.open(
        endpoint,
        method=method,
    )

    assert response.status_code in (401, 302)

    if response.status_code == 302:
        assert "/auth/login" in response.headers["Location"]


def test_nonexistent_listing(client, favorite_data):
    login_as(client, favorite_data["buyer_id"])

    response = add_favorite(client, 9999)

    assert response.status_code == 404


def test_unavailable_listing(
    client, database, favorite_data
):
    login_as(client, favorite_data["buyer_id"])

    listing = database.session.get(
        Listing,
        favorite_data["listing_id"],
    )

    listing.status = "unavailable"
    database.session.commit()

    response = add_favorite(client, listing.id)

    assert response.status_code == 400
    assert Favorite.query.count() == 0


def test_favorite_requires_post(client, favorite_data):
    login_as(client, favorite_data["buyer_id"])

    response = client.get(
        f"/listings/{favorite_data['listing_id']}/favorite"
    )

    assert response.status_code == 405


def test_favorite_button(client, favorite_data):
    login_as(client, favorite_data["buyer_id"])

    listing_id = favorite_data["listing_id"]

    response = client.get(f"/listings/{listing_id}")

    assert b"Add to Favorites" in response.data

    add_favorite(client, listing_id)

    response = client.get(f"/listings/{listing_id}")

    assert b"Remove from Favorites" in response.data