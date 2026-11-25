from src.bookloop.models.user import User


def create_test_user(database):
    """Create a test user directly in the database."""
    user = User(
        name="Test Student",
        email="student@example.com",
        role="admin",
        bio="Computer Science student",
        city="Baku",
    )
    user.set_password("SecurePass123")

    database.session.add(user)
    database.session.commit()

    return user


def login_test_user(client):
    """Log in using the test user's credentials."""
    return client.post(
        "/auth/login",
        data={
            "email": "student@example.com",
            "password": "SecurePass123",
        },
        follow_redirects=True,
    )


def test_guest_cannot_view_profile(client):
    response = client.get("/profile/")

    assert response.status_code == 302
    assert "/auth/login" in response.location


def test_authenticated_user_can_view_profile(client, database):
    user = create_test_user(database)
    login_test_user(client)

    response = client.get("/profile/")

    assert response.status_code == 200
    assert user.name.encode() in response.data
    assert user.email.encode() in response.data
    assert b"Baku" in response.data
    assert b"Computer Science student" in response.data


def test_authenticated_user_can_edit_profile(client, database):
    user = create_test_user(database)
    login_test_user(client)

    response = client.post(
        "/profile/edit",
        data={
            "name": "Updated Student",
            "bio": "Updated biography",
            "city": "Ganja",
            "profile_image": "",
            "submit": "Save Changes",
        },
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Updated Student" in response.data

    updated_user = database.session.get(User, user.id)

    assert updated_user.name == "Updated Student"
    assert updated_user.bio == "Updated biography"
    assert updated_user.city == "Ganja"


def test_profile_edit_does_not_change_email_or_role(client, database):
    user = create_test_user(database)
    original_email = user.email
    original_role = user.role

    login_test_user(client)

    client.post(
        "/profile/edit",
        data={
            "name": "Another Student",
            "bio": "New biography",
            "city": "Baku",
            "profile_image": "",
            "submit": "Save Changes",
        },
        follow_redirects=True,
    )

    updated_user = database.session.get(User, user.id)

    assert updated_user.email == original_email
    assert updated_user.role == original_role


def test_profile_rejects_invalid_name(client, database):
    user = create_test_user(database)
    login_test_user(client)

    response = client.post(
        "/profile/edit",
        data={
            "name": "A",
            "bio": "New biography",
            "city": "Baku",
            "profile_image": "",
            "submit": "Save Changes",
        },
    )

    assert response.status_code == 200

    updated_user = database.session.get(User, user.id)

    assert updated_user.name == "Test Student"
