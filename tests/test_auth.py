from src.bookloop.models.user import User


def test_registration_page_loads(client):
    response = client.get("/auth/register")

    assert response.status_code == 200
    assert b"Join BookLoop" in response.data


def test_successful_registration(client, database):
    response = client.post(
        "/auth/register",
        data={
            "name": "Test Student",
            "email": "student@example.com",
            "password": "SecurePass123",
            "confirm_password": "SecurePass123",
            "submit": "Create Account",
        },
    )

    assert response.status_code == 302

    user = User.query.filter_by(
        email="student@example.com"
    ).first()

    assert user is not None
    assert user.name == "Test Student"
    assert user.password_hash != "SecurePass123"
    assert user.check_password("SecurePass123")
    assert not user.check_password("WrongPassword123")


def test_registration_normalizes_email(client, database):
    response = client.post(
        "/auth/register",
        data={
            "name": "Test Student",
            "email": "  STUDENT@EXAMPLE.COM  ",
            "password": "SecurePass123",
            "confirm_password": "SecurePass123",
            "submit": "Create Account",
        },
    )

    assert response.status_code == 302

    user = User.query.filter_by(
        email="student@example.com"
    ).first()

    assert user is not None


def test_duplicate_email_is_rejected(client, database):
    first_response = client.post(
        "/auth/register",
        data={
            "name": "First Student",
            "email": "duplicate@example.com",
            "password": "SecurePass123",
            "confirm_password": "SecurePass123",
            "submit": "Create Account",
        },
    )

    assert first_response.status_code == 302

    second_response = client.post(
        "/auth/register",
        data={
            "name": "Second Student",
            "email": "DUPLICATE@example.com",
            "password": "AnotherPass123",
            "confirm_password": "AnotherPass123",
            "submit": "Create Account",
        },
    )

    assert second_response.status_code == 200
    assert b"already exists" in second_response.data

    users = User.query.filter_by(
        email="duplicate@example.com"
    ).all()

    assert len(users) == 1


def test_passwords_must_match(client, database):
    response = client.post(
        "/auth/register",
        data={
            "name": "Test Student",
            "email": "student@example.com",
            "password": "SecurePass123",
            "confirm_password": "DifferentPass123",
            "submit": "Create Account",
        },
    )

    assert response.status_code == 200
    assert b"Passwords must match" in response.data

    user = User.query.filter_by(
        email="student@example.com"
    ).first()

    assert user is None


def test_short_password_is_rejected(client, database):
    response = client.post(
        "/auth/register",
        data={
            "name": "Test Student",
            "email": "student@example.com",
            "password": "short",
            "confirm_password": "short",
            "submit": "Create Account",
        },
    )

    assert response.status_code == 200
    assert b"at least 8 characters" in response.data

    user = User.query.filter_by(
        email="student@example.com"
    ).first()

    assert user is None


def test_invalid_email_is_rejected(client, database):
    response = client.post(
        "/auth/register",
        data={
            "name": "Test Student",
            "email": "not-an-email",
            "password": "SecurePass123",
            "confirm_password": "SecurePass123",
            "submit": "Create Account",
        },
    )

    assert response.status_code == 200

    user = User.query.filter_by(
        email="not-an-email"
    ).first()

    assert user is None
