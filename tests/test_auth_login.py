from src.bookloop.models.user import User


def create_test_user(database):
    """Create a user for authentication tests."""

    user = User(
        name="Test Student",
        email="student@example.com",
    )

    user.set_password("SecurePass123")

    database.session.add(user)
    database.session.commit()

    return user


def test_login_page_loads(client):
    response = client.get("/auth/login")

    assert response.status_code == 200
    assert b"Welcome Back" in response.data


def test_successful_login(client, database):
    create_test_user(database)

    response = client.post(
        "/auth/login",
        data={
            "email": "student@example.com",
            "password": "SecurePass123",
            "submit": "Log In",
        },
    )

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/")


def test_login_normalizes_email(client, database):
    create_test_user(database)

    response = client.post(
        "/auth/login",
        data={
            "email": "  STUDENT@EXAMPLE.COM  ",
            "password": "SecurePass123",
            "submit": "Log In",
        },
    )

    assert response.status_code == 302


def test_login_rejects_incorrect_password(client, database):
    create_test_user(database)

    response = client.post(
        "/auth/login",
        data={
            "email": "student@example.com",
            "password": "WrongPassword123",
            "submit": "Log In",
        },
    )

    assert response.status_code == 200
    assert b"Invalid email address or password" in response.data


def test_login_rejects_unknown_email(client):
    response = client.post(
        "/auth/login",
        data={
            "email": "unknown@example.com",
            "password": "SecurePass123",
            "submit": "Log In",
        },
    )

    assert response.status_code == 200
    assert b"Invalid email address or password" in response.data


def test_successful_logout(client, database):
    create_test_user(database)

    client.post(
        "/auth/login",
        data={
            "email": "student@example.com",
            "password": "SecurePass123",
            "submit": "Log In",
        },
    )

    response = client.post("/auth/logout")

    assert response.status_code == 302

    with client.session_transaction() as session:
        assert "_user_id" not in session


def test_logout_requires_authentication(client):
    response = client.post("/auth/logout")

    assert response.status_code == 302
    assert "/auth/login" in response.headers["Location"]


def test_login_rejects_external_next_url(client, database):
    create_test_user(database)

    response = client.post(
        "/auth/login?next=https://example.com",
        data={
            "email": "student@example.com",
            "password": "SecurePass123",
            "submit": "Log In",
        },
    )

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/")


def test_login_redirects_to_safe_next_url(client, database):
    create_test_user(database)

    response = client.post(
        "/auth/login?next=/books",
        data={
            "email": "student@example.com",
            "password": "SecurePass123",
            "submit": "Log In",
        },
    )

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/books")