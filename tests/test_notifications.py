from flask import g

from src.bookloop.models import User, Notification


def create_user(database, name, email):
    user = User(name=name, email=email)
    user.set_password("TestPassword123")
    database.session.add(user)
    database.session.flush()
    return user


def login_as(client, user_id):
    with client.session_transaction() as session:
        session.clear()
        session["_user_id"] = str(user_id)
        session["_fresh"] = True

    g.pop("_login_user", None)


def test_notifications_page_requires_login(client):
    response = client.get("/notifications")

    assert response.status_code == 302
    assert "/login" in response.location


def test_notifications_page_shows_only_current_users_notifications(
    client, database
):
    user = create_user(database, "User One", "one@example.com")
    other = create_user(database, "User Two", "two@example.com")

    database.session.add_all([
        Notification(user_id=user.id, message="Your exchange was accepted."),
        Notification(user_id=user.id, message="You received a new request."),
        Notification(user_id=other.id, message="Private notification."),
    ])
    database.session.commit()

    login_as(client, user.id)
    response = client.get("/notifications")

    assert response.status_code == 200
    assert b"Your exchange was accepted." in response.data
    assert b"You received a new request." in response.data
    assert b"Private notification." not in response.data


def test_open_notification_marks_it_as_read(client, database):
    user = create_user(database, "User One", "one@example.com")
    notification = Notification(
        user_id=user.id,
        message="Your exchange was accepted.",
    )
    database.session.add(notification)
    database.session.commit()

    notification_id = notification.id
    login_as(client, user.id)

    response = client.post(
        f"/notifications/{notification_id}/open"
    )

    assert response.status_code == 302
    assert response.location.endswith("/my-exchanges")

    updated = database.session.get(Notification, notification_id)
    assert updated.is_read is True


def test_user_cannot_open_another_users_notification(client, database):
    user = create_user(database, "User One", "one@example.com")
    other = create_user(database, "User Two", "two@example.com")

    notification = Notification(
        user_id=other.id,
        message="Private notification.",
    )
    database.session.add(notification)
    database.session.commit()

    notification_id = notification.id
    login_as(client, user.id)

    response = client.post(
        f"/notifications/{notification_id}/open"
    )

    assert response.status_code == 404

    unchanged = database.session.get(Notification, notification_id)
    assert unchanged.is_read is False


def test_mark_all_read_only_affects_current_user(client, database):
    user = create_user(database, "User One", "one@example.com")
    other = create_user(database, "User Two", "two@example.com")

    own_notifications = [
        Notification(user_id=user.id, message="First notification."),
        Notification(user_id=user.id, message="Second notification."),
    ]
    other_notification = Notification(
        user_id=other.id,
        message="Other user's notification.",
    )

    database.session.add_all(own_notifications + [other_notification])
    database.session.commit()

    other_notification_id = other_notification.id
    own_notification_ids = [item.id for item in own_notifications]

    login_as(client, user.id)
    response = client.post("/notifications/mark-all-read")

    assert response.status_code == 302
    assert response.location.endswith("/notifications")

    for notification_id in own_notification_ids:
        notification = database.session.get(Notification, notification_id)
        assert notification.is_read is True

    untouched = database.session.get(
        Notification,
        other_notification_id,
    )
    assert untouched.is_read is False


def test_notification_badge_shows_unread_count(client, database):
    user = create_user(database, "User One", "one@example.com")

    database.session.add_all([
        Notification(user_id=user.id, message="First unread."),
        Notification(user_id=user.id, message="Second unread."),
        Notification(
            user_id=user.id,
            message="Already read.",
            is_read=True,
        ),
    ])
    database.session.commit()

    login_as(client, user.id)
    response = client.get("/notifications")

    assert response.status_code == 200
    assert b"notifications" in response.data
    assert b">2</span>" in response.data
