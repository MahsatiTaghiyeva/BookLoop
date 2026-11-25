import pytest

from src.bookloop.models.user import User
from src.bookloop.repositories.user_repository import UserRepository
from src.bookloop.services.auth_service import (
    AuthService,
    EmailAlreadyRegisteredError,
    InvalidCredentialsError,
)


# ==========================================
# USER REPOSITORY TESTS
# ==========================================

def test_user_repository_get_by_email(database):
    user = User(
        name="Repository Student",
        email="repository@example.com",
    )
    user.set_password("SecurePass123")

    repository = UserRepository()
    repository.save(user)

    found_user = repository.get_by_email("repository@example.com")

    assert found_user is not None
    assert found_user.name == "Repository Student"
    assert found_user.email == "repository@example.com"


def test_user_repository_normalizes_email(database):
    user = User(
        name="Repository Student",
        email="student@example.com",
    )
    user.set_password("SecurePass123")

    repository = UserRepository()
    repository.save(user)

    found_user = repository.get_by_email(
        "  STUDENT@EXAMPLE.COM  "
    )

    assert found_user is not None
    assert found_user.email == "student@example.com"


def test_user_repository_get_by_id(database):
    user = User(
        name="Repository Student",
        email="student@example.com",
    )
    user.set_password("SecurePass123")

    repository = UserRepository()
    repository.save(user)

    found_user = repository.get_by_id(user.id)

    assert found_user is not None
    assert found_user.id == user.id


# ==========================================
# AUTH SERVICE — REGISTRATION TESTS
# ==========================================

def test_auth_service_registers_user(database):
    service = AuthService()

    user = service.register_user(
        name="Service Student",
        email="  STUDENT@EXAMPLE.COM  ",
        password="SecurePass123",
    )

    assert user.id is not None
    assert user.name == "Service Student"
    assert user.email == "student@example.com"
    assert user.password_hash != "SecurePass123"
    assert user.check_password("SecurePass123")


def test_auth_service_rejects_duplicate_email(database):
    service = AuthService()

    service.register_user(
        name="First Student",
        email="student@example.com",
        password="SecurePass123",
    )

    with pytest.raises(EmailAlreadyRegisteredError):
        service.register_user(
            name="Second Student",
            email="STUDENT@EXAMPLE.COM",
            password="AnotherPass123",
        )

    users = User.query.filter_by(
        email="student@example.com"
    ).all()

    assert len(users) == 1


# ==========================================
# AUTH SERVICE — LOGIN TESTS
# ==========================================

def test_auth_service_authenticates_user(database):
    service = AuthService()

    service.register_user(
        name="Login Student",
        email="student@example.com",
        password="SecurePass123",
    )

    user = service.authenticate_user(
        email="STUDENT@EXAMPLE.COM",
        password="SecurePass123",
    )

    assert user is not None
    assert user.name == "Login Student"
    assert user.email == "student@example.com"


def test_auth_service_rejects_wrong_password(database):
    service = AuthService()

    service.register_user(
        name="Login Student",
        email="student@example.com",
        password="SecurePass123",
    )

    with pytest.raises(InvalidCredentialsError):
        service.authenticate_user(
            email="student@example.com",
            password="WrongPassword123",
        )


def test_auth_service_rejects_unknown_email(database):
    service = AuthService()

    with pytest.raises(InvalidCredentialsError):
        service.authenticate_user(
            email="unknown@example.com",
            password="SecurePass123",
        )


def test_auth_service_normalizes_email_during_login(database):
    service = AuthService()

    service.register_user(
        name="Login Student",
        email="student@example.com",
        password="SecurePass123",
    )

    user = service.authenticate_user(
        email="  STUDENT@EXAMPLE.COM  ",
        password="SecurePass123",
    )

    assert user.email == "student@example.com"
