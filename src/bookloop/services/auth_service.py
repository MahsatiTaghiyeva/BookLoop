from sqlalchemy.exc import IntegrityError

from src.bookloop.models.user import User
from src.bookloop.repositories.user_repository import UserRepository


class EmailAlreadyRegisteredError(Exception):
    """Raised when an email address is already registered."""
    pass


class InvalidCredentialsError(Exception):
    """Raised when login credentials are incorrect."""
    pass


class AuthService:
    """
    Service responsible for registration and authentication.

    Business logic belongs here rather than in Flask routes.
    """

    def __init__(self, user_repository=None):
        self.user_repository = user_repository or UserRepository()

    def register_user(self, name, email, password):
        """Register a new user."""

        name = name.strip()
        email = email.strip().lower()

        existing_user = self.user_repository.get_by_email(email)

        if existing_user is not None:
            raise EmailAlreadyRegisteredError(
                "An account with this email address already exists."
            )

        user = User(
            name=name,
            email=email,
        )

        user.set_password(password)

        try:
            self.user_repository.save(user)

        except IntegrityError:
            raise EmailAlreadyRegisteredError(
                "An account with this email address already exists."
            )

        return user

    def authenticate_user(self, email, password):
        """
        Authenticate a user using email and password.

        Returns:
            The authenticated User object.

        Raises:
            InvalidCredentialsError:
                If the email does not exist or the password is incorrect.
        """

        email = email.strip().lower()

        user = self.user_repository.get_by_email(email)

        if user is None or not user.check_password(password):
            raise InvalidCredentialsError(
                "Invalid email address or password."
            )

        return user