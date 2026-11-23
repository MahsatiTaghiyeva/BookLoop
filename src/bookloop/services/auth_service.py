from sqlalchemy.exc import IntegrityError

from src.bookloop.models.user import User
from src.bookloop.repositories.user_repository import UserRepository


class EmailAlreadyRegisteredError(Exception):
    """
    Raised when someone attempts to register
    with an email address that already exists.
    """
    pass


class AuthService:
    """
    Service responsible for authentication-related business logic.
    """

    def __init__(self, user_repository=None):
        """
        Initialize the service.

        A repository can be injected for testing.
        If none is provided, use the real UserRepository.
        """
        self.user_repository = user_repository or UserRepository()

    def register_user(self, name, email, password):
        """
        Register a new user.

        Steps:
        1. Normalize the user's information.
        2. Check whether the email is already registered.
        3. Create a User object.
        4. Hash the password.
        5. Save the user through UserRepository.

        Returns:
            The newly created User object.

        Raises:
            EmailAlreadyRegisteredError if the email already exists.
        """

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
            # Handles a possible duplicate-email race condition:
            # another registration may have inserted the email
            # after our initial check.
            raise EmailAlreadyRegisteredError(
                "An account with this email address already exists."
            )

        return user
