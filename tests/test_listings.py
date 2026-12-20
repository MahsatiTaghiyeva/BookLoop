from decimal import Decimal

import pytest

from src.bookloop.models import (
    User,
    Book,
    Category,
    Listing,
)


@pytest.fixture
def listing_data(database):
    category = Category(name="Fantasy")
    database.session.add(category)
    database.session.flush()

    book = Book(
        title="The Hobbit",
        author="J.R.R. Tolkien",
        category_id=category.id,
    )

    seller = User(
        name="Test Seller",
        email="seller@example.com",
    )
    seller.set_password("TestPassword123")

    other_user = User(
        name="Other User",
        email="other@example.com",
    )
    other_user.set_password("TestPassword123")

    database.session.add_all([
        book,
        seller,
        other_user,
    ])
    database.session.flush()

    listing = Listing(
        book_id=book.id,
        seller_id=seller.id,
        listing_type="for_sale",
        condition="good",
        price=Decimal("10.00"),
        description="A book in good condition.",
        status="active",
    )

    database.session.add(listing)
    database.session.commit()

    return {
        "book_id": book.id,
        "seller_id": seller.id,
        "other_user_id": other_user.id,
        "listing_id": listing.id,
    }


def login_as(client, user_id):
    with client.session_transaction() as session:
        session["_user_id"] = str(user_id)
        session["_fresh"] = True


def test_empty_listings(client):
    response = client.get("/listings")

    assert response.status_code == 200
    assert b"No listings found." in response.data


def test_listings_page(client, listing_data):
    response = client.get("/listings")

    assert response.status_code == 200
    assert b"The Hobbit" in response.data
    assert b"10.00" in response.data


def test_listing_details(client, listing_data):
    listing_id = listing_data["listing_id"]

    response = client.get(
        f"/listings/{listing_id}"
    )

    assert response.status_code == 200
    assert b"The Hobbit" in response.data
    assert b"Test Seller" in response.data


def test_listing_not_found(client):
    response = client.get("/listings/999")

    assert response.status_code == 404


def test_create_listing(client, database, listing_data):
    login_as(client, listing_data["seller_id"])

    response = client.post(
        "/listings/create",
        data={
            "book_id": listing_data["book_id"],
            "listing_type": "for_sale",
            "condition": "like_new",
            "price": "15.00",
            "description": "New test listing",
        },
    )

    assert response.status_code == 302

    listing = Listing.query.filter_by(
        description="New test listing"
    ).first()

    assert listing is not None
    assert listing.price == Decimal("15.00")
    assert listing.seller_id == listing_data["seller_id"]


def test_edit_listing(client, database, listing_data):
    login_as(client, listing_data["seller_id"])

    listing_id = listing_data["listing_id"]

    response = client.post(
        f"/listings/{listing_id}/edit",
        data={
            "book_id": listing_data["book_id"],
            "listing_type": "for_sale",
            "condition": "like_new",
            "price": "20.00",
            "description": "Updated listing",
        },
    )

    assert response.status_code == 302

    listing = database.session.get(
        Listing, listing_id
    )

    assert listing.price == Decimal("20.00")
    assert listing.description == "Updated listing"


def test_delete_listing(client, database, listing_data):
    login_as(client, listing_data["seller_id"])

    listing_id = listing_data["listing_id"]

    response = client.post(
        f"/listings/{listing_id}/delete"
    )

    assert response.status_code == 302

    listing = database.session.get(
        Listing, listing_id
    )

    assert listing.status == "unavailable"

    response = client.get("/listings")

    assert b"The Hobbit" not in response.data


def test_other_user_cannot_edit(client, listing_data):
    login_as(client, listing_data["other_user_id"])

    listing_id = listing_data["listing_id"]

    response = client.get(
        f"/listings/{listing_id}/edit"
    )

    assert response.status_code == 403


def test_other_user_cannot_delete(client, listing_data):
    login_as(client, listing_data["other_user_id"])

    listing_id = listing_data["listing_id"]

    response = client.post(
        f"/listings/{listing_id}/delete"
    )

    assert response.status_code == 403


def test_my_listings(client, listing_data):
    login_as(client, listing_data["seller_id"])

    response = client.get("/my-listings")

    assert response.status_code == 200
    assert b"The Hobbit" in response.data


def test_my_listings_excludes_other_users(
    client, listing_data
):
    login_as(client, listing_data["other_user_id"])

    response = client.get("/my-listings")

    assert response.status_code == 200
    assert b"You have no listings yet." in response.data
    assert b"The Hobbit" not in response.data

@pytest.mark.parametrize(
    "price",
    [
        "",
        "0",
        "-5",
        "abc",
        "100000000",
        "NaN",
        "Infinity",
        "-Infinity",
        "10.999",
    ],
)
def test_invalid_sale_price(
    client, database, listing_data, price
):
    login_as(client, listing_data["seller_id"])

    initial_count = Listing.query.count()

    response = client.post(
        "/listings/create",
        data={
            "book_id": listing_data["book_id"],
            "listing_type": "for_sale",
            "condition": "good",
            "price": price,
            "description": "Invalid price listing",
        },
    )

    assert response.status_code == 200
    assert Listing.query.count() == initial_count


def test_create_exchange_listing(
    client, database, listing_data
):
    login_as(client, listing_data["seller_id"])

    response = client.post(
        "/listings/create",
        data={
            "book_id": listing_data["book_id"],
            "listing_type": "for_exchange",
            "condition": "good",
            "price": "",
            "description": "Exchange test listing",
        },
    )

    assert response.status_code == 302

    listing = Listing.query.filter_by(
        description="Exchange test listing"
    ).first()

    assert listing is not None
    assert listing.price is None
    assert listing.listing_type == "for_exchange"


def test_exchange_listing_rejects_price(
    client, database, listing_data
):
    login_as(client, listing_data["seller_id"])

    initial_count = Listing.query.count()

    response = client.post(
        "/listings/create",
        data={
            "book_id": listing_data["book_id"],
            "listing_type": "for_exchange",
            "condition": "good",
            "price": "10.00",
            "description": "Invalid exchange",
        },
    )

    assert response.status_code == 200
    assert Listing.query.count() == initial_count


def test_invalid_book_id(
    client, database, listing_data
):
    login_as(client, listing_data["seller_id"])

    initial_count = Listing.query.count()

    response = client.post(
        "/listings/create",
        data={
            "book_id": 99999,
            "listing_type": "for_sale",
            "condition": "good",
            "price": "10.00",
            "description": "Invalid book",
        },
    )

    assert response.status_code == 200
    assert Listing.query.count() == initial_count


def test_invalid_listing_type(
    client, database, listing_data
):
    login_as(client, listing_data["seller_id"])

    initial_count = Listing.query.count()

    response = client.post(
        "/listings/create",
        data={
            "book_id": listing_data["book_id"],
            "listing_type": "invalid_type",
            "condition": "good",
            "price": "10.00",
            "description": "Invalid type",
        },
    )

    assert response.status_code == 200
    assert Listing.query.count() == initial_count


def test_invalid_listing_condition(
    client, database, listing_data
):
    login_as(client, listing_data["seller_id"])

    initial_count = Listing.query.count()

    response = client.post(
        "/listings/create",
        data={
            "book_id": listing_data["book_id"],
            "listing_type": "for_sale",
            "condition": "invalid_condition",
            "price": "10.00",
            "description": "Invalid condition",
        },
    )

    assert response.status_code == 200
    assert Listing.query.count() == initial_count


def test_delete_requires_post(client, listing_data):
    login_as(client, listing_data["seller_id"])

    listing_id = listing_data["listing_id"]

    response = client.get(
        f"/listings/{listing_id}/delete"
    )

    assert response.status_code == 405

@pytest.mark.parametrize(
    "method, endpoint",
    [
        ("GET", "/listings/create"),
        ("POST", "/listings/create"),
        ("GET", "/listings/1/edit"),
        ("POST", "/listings/1/edit"),
        ("POST", "/listings/1/delete"),
        ("GET", "/my-listings"),
    ],
)
def test_anonymous_user_protection(
    client, listing_data, method, endpoint
):
    response = client.open(
        endpoint,
        method=method,
    )

    assert response.status_code in (401, 302)

    if response.status_code == 302:
        assert "/auth/login" in response.headers["Location"]

@pytest.mark.parametrize(
    "status",
    ["reserved", "sold", "exchanged", "unavailable"],
)
def test_locked_listing_cannot_be_edited_or_removed(
    client, database, listing_data, status
):
    listing = database.session.get(
        Listing, listing_data["listing_id"]
    )
    listing.status = status
    database.session.commit()

    login_as(client, listing_data["seller_id"])

    listing_id = listing.id

    assert client.get(
        f"/listings/{listing_id}/edit"
    ).status_code == 409

    assert client.post(
        f"/listings/{listing_id}/delete"
    ).status_code == 409

    database.session.refresh(listing)
    assert listing.status == status


def test_listing_cannot_be_removed_twice(
    client, database, listing_data
):
    login_as(client, listing_data["seller_id"])
    listing_id = listing_data["listing_id"]

    assert client.post(
        f"/listings/{listing_id}/delete"
    ).status_code == 302

    assert client.post(
        f"/listings/{listing_id}/delete"
    ).status_code == 409

    listing = database.session.get(Listing, listing_id)
    assert listing.status == "unavailable"


@pytest.mark.parametrize("status", ["pending", "accepted"])
def test_purchase_request_locks_listing(
    client, database, listing_data, status
):
    from src.bookloop.models import PurchaseRequest

    listing_id = listing_data["listing_id"]

    purchase = PurchaseRequest(
        listing_id=listing_id,
        buyer_id=listing_data["other_user_id"],
        status=status,
    )

    database.session.add(purchase)
    database.session.commit()

    login_as(client, listing_data["seller_id"])

    assert client.get(
        f"/listings/{listing_id}/edit"
    ).status_code == 400

    assert client.post(
        f"/listings/{listing_id}/delete"
    ).status_code == 400

    listing = database.session.get(Listing, listing_id)
    assert listing.status == "active"


def test_pending_exchange_locks_listing(
    client, database, listing_data
):
    from src.bookloop.models import ExchangeRequest

    listing = database.session.get(
        Listing, listing_data["listing_id"]
    )

    listing.listing_type = "sale_or_exchange"

    offered = Listing(
        book_id=listing_data["book_id"],
        seller_id=listing_data["other_user_id"],
        listing_type="for_exchange",
        condition="good",
        status="active",
    )

    database.session.add(offered)
    database.session.flush()

    exchange = ExchangeRequest(
        offered_listing_id=offered.id,
        requested_listing_id=listing.id,
        proposer_id=listing_data["other_user_id"],
        receiver_id=listing_data["seller_id"],
        status="pending",
    )

    database.session.add(exchange)
    database.session.commit()

    login_as(client, listing_data["seller_id"])

    assert client.get(
        f"/listings/{listing.id}/edit"
    ).status_code == 400

    assert client.post(
        f"/listings/{listing.id}/delete"
    ).status_code == 400


@pytest.mark.parametrize(
    "status", ["reserved", "sold", "exchanged", "unavailable"]
)
def test_inactive_listing_hidden_from_marketplace(
    client, database, listing_data, status
):
    listing = database.session.get(
        Listing, listing_data["listing_id"]
    )
    listing.status = status
    database.session.commit()

    response = client.get(f"/listings?status={status}")

    assert response.status_code == 200
    assert b"The Hobbit" not in response.data


@pytest.mark.parametrize(
    "status",
    ["reserved", "sold", "exchanged", "unavailable"],
)
def test_inactive_listing_heading(client, database, listing_data, status):
    listing = database.session.get(Listing, listing_data["listing_id"])
    listing.status = status
    database.session.commit()

    login_as(client, listing_data["seller_id"])
    response = client.get(f"/listings/{listing.id}")

    assert response.status_code == 200
    assert b"Listing unavailable" in response.data
    assert b"Available for exchange" not in response.data


@pytest.mark.parametrize(
    "listing_type, price, expected",
    [
        ("for_sale", Decimal("10.00"), b"10.00 AZN"),
        ("for_exchange", None, b"Available for exchange"),
    ],
)
def test_active_listing_heading(
    client, database, listing_data, listing_type, price, expected
):
    listing = database.session.get(Listing, listing_data["listing_id"])
    listing.listing_type = listing_type
    listing.price = price
    database.session.commit()

    login_as(client, listing_data["seller_id"])
    response = client.get(f"/listings/{listing.id}")

    assert response.status_code == 200
    assert expected in response.data
    assert b"Listing unavailable" not in response.data
