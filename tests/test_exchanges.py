import pytest

from flask import g

from src.bookloop.models import (
    User,
    Book,
    Category,
    Listing,
    ExchangeRequest,
)


@pytest.fixture
def exchange_data(database):
    category = Category(name="Fantasy")

    proposer = User(
        name="Proposer",
        email="proposer@example.com",
    )

    receiver = User(
        name="Receiver",
        email="receiver@example.com",
    )

    outsider = User(
        name="Outsider",
        email="outsider@example.com",
    )

    for user in (proposer, receiver, outsider):
        user.set_password("TestPassword123")

    database.session.add_all([
        category,
        proposer,
        receiver,
        outsider,
    ])
    database.session.flush()

    book1 = Book(
        title="The Hobbit",
        author="Tolkien",
        category_id=category.id,
    )

    book2 = Book(
        title="Harry Potter",
        author="Rowling",
        category_id=category.id,
    )

    database.session.add_all([book1, book2])
    database.session.flush()

    offered = Listing(
        book_id=book1.id,
        seller_id=proposer.id,
        listing_type="for_exchange",
        condition="good",
        status="active",
    )

    requested = Listing(
        book_id=book2.id,
        seller_id=receiver.id,
        listing_type="for_exchange",
        condition="good",
        status="active",
    )

    database.session.add_all([
        offered, requested
    ])
    database.session.commit()

    return {
        "proposer": proposer.id,
        "receiver": receiver.id,
        "outsider": outsider.id,
        "offered": offered.id,
        "requested": requested.id,
    }


def login_as(client, user_id):
    with client.session_transaction() as session:
        session.clear()
        session["_user_id"] = str(user_id)
        session["_fresh"] = True

    g.pop("_login_user", None)


def send_request(client, data):
    login_as(client, data["proposer"])

    return client.post(
        f"/exchanges/create/{data['requested']}",
        data={
            "offered_listing_id": data["offered"]
        },
    )


def get_exchange():
    return ExchangeRequest.query.first()


def update(client, exchange_id, action):
    return client.post(
        f"/exchanges/{exchange_id}/{action}"
    )


def test_create_exchange(client, exchange_data):
    response = send_request(client, exchange_data)

    assert response.status_code == 302

    exchange = get_exchange()

    assert exchange is not None
    assert exchange.status == "pending"
    assert exchange.proposer_id == exchange_data["proposer"]
    assert exchange.receiver_id == exchange_data["receiver"]


def test_duplicate_exchange(client, exchange_data):
    send_request(client, exchange_data)
    send_request(client, exchange_data)

    assert ExchangeRequest.query.count() == 1


def test_accept_exchange(client, exchange_data):
    send_request(client, exchange_data)

    exchange = get_exchange()

    login_as(client, exchange_data["receiver"])

    response = update(client, exchange.id, "accept")

    assert response.status_code == 302
    assert exchange.status == "accepted"
    assert exchange.offered_listing.status == "reserved"
    assert exchange.requested_listing.status == "reserved"


def test_reject_exchange(client, exchange_data):
    send_request(client, exchange_data)

    exchange = get_exchange()

    login_as(client, exchange_data["receiver"])

    response = update(client, exchange.id, "reject")

    assert response.status_code == 302
    assert exchange.status == "rejected"
    assert exchange.offered_listing.status == "active"


def test_cancel_exchange(client, exchange_data):
    send_request(client, exchange_data)

    exchange = get_exchange()

    response = update(client, exchange.id, "cancel")

    assert response.status_code == 302
    assert exchange.status == "cancelled"


def test_complete_exchange(client, exchange_data):
    send_request(client, exchange_data)

    exchange = get_exchange()

    login_as(client, exchange_data["receiver"])

    update(client, exchange.id, "accept")

    response = update(client, exchange.id, "complete")

    assert response.status_code == 302
    assert exchange.status == "completed"
    assert exchange.offered_listing.status == "exchanged"
    assert exchange.requested_listing.status == "exchanged"


def test_cancel_accepted_exchange(client, exchange_data):
    send_request(client, exchange_data)

    exchange = get_exchange()

    login_as(client, exchange_data["receiver"])

    update(client, exchange.id, "accept")

    response = update(client, exchange.id, "cancel")

    assert response.status_code == 302
    assert exchange.status == "cancelled"
    assert exchange.offered_listing.status == "active"
    assert exchange.requested_listing.status == "active"


def test_proposer_cannot_accept(client, exchange_data):
    send_request(client, exchange_data)

    exchange = get_exchange()

    response = update(client, exchange.id, "accept")

    assert response.status_code == 403
    assert exchange.status == "pending"


def test_outsider_cannot_update(client, exchange_data):
    send_request(client, exchange_data)

    exchange = get_exchange()

    login_as(client, exchange_data["outsider"])

    response = update(client, exchange.id, "accept")

    assert response.status_code == 403


def test_cannot_complete_pending(client, exchange_data):
    send_request(client, exchange_data)

    exchange = get_exchange()

    login_as(client, exchange_data["receiver"])

    response = update(client, exchange.id, "complete")

    assert response.status_code == 400


def test_cannot_exchange_own_listing(client, exchange_data):
    login_as(client, exchange_data["proposer"])

    response = client.get(
        f"/exchanges/create/{exchange_data['offered']}"
    )

    assert response.status_code == 400


def test_invalid_offered_listing(client, exchange_data):
    login_as(client, exchange_data["proposer"])

    response = client.post(
        f"/exchanges/create/{exchange_data['requested']}",
        data={"offered_listing_id": 9999},
    )

    assert response.status_code == 400


def test_anonymous_exchange(client, exchange_data):
    response = client.get("/my-exchanges")

    assert response.status_code in (401, 302)


def test_my_exchanges(client, exchange_data):
    send_request(client, exchange_data)

    response = client.get("/my-exchanges")

    assert response.status_code == 200
    assert b"The Hobbit" in response.data
    assert b"Harry Potter" in response.data


def test_exchange_privacy(client, exchange_data):
    send_request(client, exchange_data)

    login_as(client, exchange_data["outsider"])

    response = client.get("/my-exchanges")

    assert response.status_code == 200
    assert b"The Hobbit" not in response.data
    assert b"Harry Potter" not in response.data


def test_unavailable_exchange(
    client, database, exchange_data
):
    listing = database.session.get(
        Listing,
        exchange_data["requested"],
    )

    listing.status = "unavailable"
    database.session.commit()

    response = send_request(client, exchange_data)

    assert response.status_code == 400
    assert ExchangeRequest.query.count() == 0


def test_exchange_form(client, exchange_data):
    login_as(client, exchange_data["proposer"])

    response = client.get(
        f"/exchanges/create/{exchange_data['requested']}"
    )

    assert response.status_code == 200
    assert b"Send Exchange Request" in response.data
    assert b"The Hobbit" in response.data