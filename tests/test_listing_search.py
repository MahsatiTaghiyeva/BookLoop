from decimal import Decimal

import pytest

from src.bookloop.models import (
    User,
    Book,
    Category,
    Listing,
)


@pytest.fixture
def search_data(database):
    fantasy = Category(name="Fantasy")
    classics = Category(name="Classics")

    seller = User(
        name="Test Seller",
        email="seller@example.com",
    )
    seller.set_password("TestPassword123")

    database.session.add_all([
        fantasy, classics, seller
    ])
    database.session.flush()

    hobbit = Book(
        title="The Hobbit",
        author="J.R.R. Tolkien",
        isbn="9780547928227",
        category_id=fantasy.id,
    )

    prince = Book(
        title="The Little Prince",
        author="Antoine de Saint-Exupery",
        category_id=classics.id,
    )

    potter = Book(
        title="Harry Potter",
        author="J.K. Rowling",
        category_id=fantasy.id,
    )

    database.session.add_all([
        hobbit, prince, potter
    ])
    database.session.flush()

    listings = [
        Listing(
            book_id=hobbit.id,
            seller_id=seller.id,
            listing_type="for_sale",
            condition="good",
            price=Decimal("10.00"),
            status="active",
        ),
        Listing(
            book_id=prince.id,
            seller_id=seller.id,
            listing_type="for_sale",
            condition="new",
            price=Decimal("25.00"),
            status="active",
        ),
        Listing(
            book_id=potter.id,
            seller_id=seller.id,
            listing_type="for_exchange",
            condition="like_new",
            price=None,
            status="active",
        ),
    ]

    database.session.add_all(listings)
    database.session.commit()

    return {
        "fantasy_id": fantasy.id,
        "classics_id": classics.id,
        "seller_id": seller.id,
        "hobbit_id": hobbit.id,
        "listing_id": listings[0].id,
    }


@pytest.mark.parametrize(
    "query",
    ["hobbit", "Tolkien", "9780547928227"],
)
def test_search(client, search_data, query):
    response = client.get(
        "/listings",
        query_string={"q": query},
    )

    assert response.status_code == 200
    assert b"The Hobbit" in response.data
    assert b"The Little Prince" not in response.data
    assert b"Harry Potter" not in response.data


def test_category_filter(client, search_data):
    response = client.get(
        "/listings",
        query_string={
            "category": search_data["fantasy_id"]
        },
    )

    assert response.status_code == 200
    assert b"The Hobbit" in response.data
    assert b"Harry Potter" in response.data
    assert b"The Little Prince" not in response.data


def test_condition_filter(client, search_data):
    response = client.get(
        "/listings?condition=new"
    )

    assert response.status_code == 200
    assert b"The Little Prince" in response.data
    assert b"The Hobbit" not in response.data


def test_listing_type_filter(client, search_data):
    response = client.get(
        "/listings?listing_type=for_exchange"
    )

    assert response.status_code == 200
    assert b"Harry Potter" in response.data
    assert b"The Hobbit" not in response.data


def test_price_range(client, search_data):
    response = client.get(
        "/listings?min_price=5&max_price=15"
    )

    assert response.status_code == 200
    assert b"The Hobbit" in response.data
    assert b"The Little Prince" not in response.data
    assert b"Harry Potter" not in response.data


@pytest.mark.parametrize(
    "query",
    [
        "min_price=abc",
        "min_price=-5",
        "min_price=30&max_price=10",
        "min_price=NaN",
        "max_price=Infinity",
    ],
)
def test_invalid_price_range(client, search_data, query):
    response = client.get(f"/listings?{query}")

    assert response.status_code == 200
    assert b"Please enter a valid price range." in response.data


def test_sort_lowest_price(client, search_data):
    response = client.get(
        "/listings?sort=price_low"
    )

    assert response.status_code == 200

    content = response.data

    assert (
        content.index(b"The Hobbit")
        < content.index(b"The Little Prince")
        < content.index(b"Harry Potter")
    )


def test_sort_highest_price(client, search_data):
    response = client.get(
        "/listings?sort=price_high"
    )

    assert response.status_code == 200

    content = response.data

    assert (
        content.index(b"The Little Prince")
        < content.index(b"The Hobbit")
        < content.index(b"Harry Potter")
    )


def test_combined_filters(client, search_data):
    response = client.get(
        "/listings",
        query_string={
            "q": "hobbit",
            "category": search_data["fantasy_id"],
            "condition": "good",
            "listing_type": "for_sale",
            "min_price": "5",
            "max_price": "15",
        },
    )

    assert response.status_code == 200
    assert b"The Hobbit" in response.data
    assert b"Harry Potter" not in response.data
    assert b"The Little Prince" not in response.data


def test_no_search_results(client, search_data):
    response = client.get(
        "/listings?q=nonexistentbook"
    )

    assert response.status_code == 200
    assert b"No listings found." in response.data


def test_status_filter(client, database, search_data):
    listing = database.session.get(
        Listing,
        search_data["listing_id"],
    )

    listing.status = "sold"
    database.session.commit()

    response = client.get("/listings?status=sold")

    assert response.status_code == 200
    assert b"The Hobbit" in response.data
    assert b"Harry Potter" not in response.data

    response = client.get("/listings")

    assert b"The Hobbit" not in response.data


def test_pagination(client, database, search_data):
    for _ in range(12):
        listing = Listing(
            book_id=search_data["hobbit_id"],
            seller_id=search_data["seller_id"],
            listing_type="for_sale",
            condition="good",
            price=Decimal("15.00"),
            status="active",
        )

        database.session.add(listing)

    database.session.commit()

    response = client.get("/listings?page=1")

    assert response.status_code == 200
    assert response.data.count(b'class="listing-card"') == 12
    assert b"Next" in response.data

    response = client.get("/listings?page=2")

    assert response.status_code == 200
    assert response.data.count(b'class="listing-card"') == 3
    assert b"Previous" in response.data


def test_pagination_preserves_filters(
    client, database, search_data
):
    for _ in range(12):
        database.session.add(
            Listing(
                book_id=search_data["hobbit_id"],
                seller_id=search_data["seller_id"],
                listing_type="for_sale",
                condition="good",
                price=Decimal("15.00"),
                status="active",
            )
        )

    database.session.commit()

    response = client.get(
        "/listings?q=hobbit&page=1"
    )

    assert response.status_code == 200
    assert b"q=hobbit" in response.data
    assert b"page=2" in response.data
    assert response.data.count(b'class="listing-card"') == 12

    response = client.get(
        "/listings?q=hobbit&page=2"
    )

    assert response.status_code == 200
    assert response.data.count(b'class="listing-card"') == 1

def test_my_listing_filter_combines_owner_and_listing_type(client, database, search_data):
    owner_id = search_data["seller_id"]
    own = database.session.get(Listing, search_data["listing_id"])
    own.listing_type = "sale_or_exchange"

    other = User(name="Other seller", email="other-filter@example.com")
    other.set_password("TestPassword123")
    database.session.add(other)
    database.session.flush()
    other_listing = Listing(
        book_id=own.book_id, seller_id=other.id, listing_type="sale_or_exchange",
        condition="good", price=Decimal("15.00"), status="active",
    )
    database.session.add(other_listing)
    database.session.commit()
    own_url = f"/listings/{own.id}".encode()
    other_url = f"/listings/{other_listing.id}".encode()

    url = "/listings?listing_type=sale_or_exchange"
    assert client.get(url + "&mine=1").status_code == 302
    with client.session_transaction() as session:
        session["_user_id"] = str(owner_id)
        session["_fresh"] = True
    from flask import g
    g.pop("_login_user", None)

    personal = client.get(url + "&mine=1")
    assert personal.status_code == 200
    assert own_url in personal.data and other_url not in personal.data
    assert b"Harry Potter" not in personal.data
    public = client.get(url)
    assert own_url in public.data and other_url in public.data
