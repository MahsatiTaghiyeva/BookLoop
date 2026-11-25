from sqlalchemy import select

from src.bookloop.extensions import db
from src.bookloop.models.user import User


class UserRepository:
    """
    Repository responsible for database operations related to users.
    """

    def get_by_email(self, email):
        """
        Find a user by email address.

        Returns:
            User object if found, otherwise None.
        """
        normalized_email = email.strip().lower()

        statement = select(User).where(
            User.email == normalized_email
        )

        return db.session.execute(statement).scalar_one_or_none()

    def get_by_id(self, user_id):
        """
        Find a user by their primary key.

        Returns:
            User object if found, otherwise None.
        """
        return db.session.get(User, user_id)

    def save(self, user):
        """
        Add a new user to the database and commit the transaction.

        Returns:
            The saved User object.

        Raises:
            IntegrityError if a database constraint is violated.
        """
        db.session.add(user)

        try:
            db.session.commit()
        except Exception:
            db.session.rollback()
            raise

        return user
