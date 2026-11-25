import pytest

from src.bookloop.auth.decorators import admin_required
from src.bookloop.models.user import User


@pytest.fixture
def protected_admin_page(app):
    """Create a temporary admin-only page for testing."""

    @admin_required
    def admin_page():
        return "Welcome, Administrator!"

    app.add_url_rule(
        "/test-admin",
        endpoint="test_admin_page",
        view_func=admin_page,
    )


def create_user(database, role):
    """Create a test user with the specified role."""

    user = User(
        name="Test User",
        email=f"{role}@example.com",
        role=role,
    )

    user.set_password("SecurePass123")

    database.session.add(user)
    database.session.commit()

    return user


def login_user(client, email):
    """Log in using test credentials."""

    return client.post(
        "/auth/login",
        data={
            "email": email,
            "password": "SecurePass123",
        },
        follow_redirects=True,
    )


def test_guest_cannot_access_admin_page(client, protected_admin_page):
    response = client.get("/test-admin")

    assert response.status_code == 302
    assert "/auth/login" in response.location


def test_regular_user_cannot_access_admin_page(
    client,
    database,
    protected_admin_page,
):
    create_user(database, "user")
    login_user(client, "user@example.com")

    response = client.get("/test-admin")

    assert response.status_code == 403


def test_admin_can_access_admin_page(
    client,
    database,
    protected_admin_page,
):
    create_user(database, "admin")
    login_user(client, "admin@example.com")

    response = client.get("/test-admin")

    assert response.status_code == 200
    assert b"Welcome, Administrator!" in response.data
