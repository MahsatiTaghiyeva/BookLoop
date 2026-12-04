from decimal import Decimal

import pytest
from flask import g

from src.bookloop.models import Book, Category, Listing, User


@pytest.fixture
def cart_data(database):
    seller = User(
        name="Cart Seller",
        email="cart-seller@example.com",
        role="user",
    )
    seller.set_password("TestPassword123!")

    buyer = User(
        name="Cart Buyer",
        email="cart-buyer@example.com",
        role="user",
    )
    buyer.set_password("TestPassword123!")

    category = Category(name="Cart Test Category")

    database.session.add_all([seller, buyer, category])
    database.session.flush()

    book = Book(
        title="Cart Test Book",
        author="Test Author",
        category_id=category.id,
    )

    database.session.add(book)
    database.session.flush()

    listing = Listing(
        book_id=book.id,
        seller_id=seller.id,
        listing_type="for_sale",
        condition="like_new",
        price=Decimal("15.00"),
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


def cart_items(client, user_id):
    with client.session_transaction() as session:
        return session.get(f"cart_{user_id}", [])


def test_empty_cart(client, cart_data):
    login_as(client, cart_data["buyer_id"])

    response = client.get("/cart")

    assert response.status_code == 200
    assert b"Your cart is empty" in response.data


def test_add_to_cart(client, cart_data):
    login_as(client, cart_data["buyer_id"])

    listing_id = cart_data["listing_id"]

    response = client.post(f"/cart/add/{listing_id}")

    assert response.status_code == 302
    assert listing_id in cart_items(
        client, cart_data["buyer_id"]
    )


def test_duplicate_cart_item(client, cart_data):
    login_as(client, cart_data["buyer_id"])

    listing_id = cart_data["listing_id"]

    client.post(f"/cart/add/{listing_id}")
    client.post(f"/cart/add/{listing_id}")

    assert cart_items(
        client, cart_data["buyer_id"]
    ) == [listing_id]


def test_remove_cart_item(client, cart_data):
    login_as(client, cart_data["buyer_id"])

    listing_id = cart_data["listing_id"]

    client.post(f"/cart/add/{listing_id}")
    response = client.post(f"/cart/remove/{listing_id}")

    assert response.status_code == 302
    assert cart_items(client, cart_data["buyer_id"]) == []


def test_clear_cart(client, cart_data):
    login_as(client, cart_data["buyer_id"])

    client.post(f"/cart/add/{cart_data['listing_id']}")

    response = client.post("/cart/clear")

    assert response.status_code == 302
    assert cart_items(client, cart_data["buyer_id"]) == []


def test_cart_total(client, cart_data):
    login_as(client, cart_data["buyer_id"])

    client.post(f"/cart/add/{cart_data['listing_id']}")

    response = client.get("/cart")

    assert response.status_code == 200
    assert b"Cart Test Book" in response.data
    assert b"Total: 15.00 AZN" in response.data


def test_cannot_add_own_listing(client, cart_data):
    login_as(client, cart_data["seller_id"])

    response = client.post(
        f"/cart/add/{cart_data['listing_id']}"
    )

    assert response.status_code == 400


def test_cannot_add_missing_listing(client, cart_data):
    login_as(client, cart_data["buyer_id"])

    response = client.post("/cart/add/999999")

    assert response.status_code == 404


@pytest.mark.parametrize(
    "status",
    ["reserved", "sold", "exchanged", "unavailable"],
)
def test_cannot_add_inactive_listing(
    client, database, cart_data, status
):
    listing = database.session.get(
        Listing, cart_data["listing_id"]
    )

    listing.status = status
    database.session.commit()

    login_as(client, cart_data["buyer_id"])

    response = client.post(f"/cart/add/{listing.id}")

    assert response.status_code == 400


def test_cannot_add_exchange_only_listing(
    client, database, cart_data
):
    listing = database.session.get(
        Listing, cart_data["listing_id"]
    )

    listing.listing_type = "for_exchange"
    listing.price = None

    database.session.commit()

    login_as(client, cart_data["buyer_id"])

    response = client.post(f"/cart/add/{listing.id}")

    assert response.status_code == 400


def test_cart_requires_login(client):
    response = client.get("/cart")

    assert response.status_code == 302
    assert "/auth/login" in response.location


def test_add_requires_login(client, cart_data):
    response = client.post(
        f"/cart/add/{cart_data['listing_id']}"
    )

    assert response.status_code == 302
    assert "/auth/login" in response.location


def test_ajax_add_to_cart(client, cart_data):
    login_as(client, cart_data["buyer_id"])

    response = client.post(
        f"/cart/add/{cart_data['listing_id']}",
        headers={
            "X-Requested-With": "XMLHttpRequest"
        },
    )

    assert response.status_code == 200
    assert response.json["success"] is True
    assert response.json["cart_count"] == 1


def test_cart_isolation(client, cart_data):
    login_as(client, cart_data["buyer_id"])

    client.post(f"/cart/add/{cart_data['listing_id']}")

    with client.session_transaction() as session:
        session["_user_id"] = str(cart_data["seller_id"])

    g.pop("_login_user", None)

    response = client.get("/cart")

    assert response.status_code == 200
    assert b"Your cart is empty" in response.data


def test_inactive_item_removed_from_cart(
    client, database, cart_data
):
    login_as(client, cart_data["buyer_id"])

    listing_id = cart_data["listing_id"]

    client.post(f"/cart/add/{listing_id}")

    listing = database.session.get(Listing, listing_id)
    listing.status = "sold"

    database.session.commit()

    response = client.get("/cart")

    assert response.status_code == 200
    assert cart_items(client, cart_data["buyer_id"]) == []