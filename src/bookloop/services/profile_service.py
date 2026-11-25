from src.bookloop.repositories.user_repository import UserRepository


class ProfileService:
    """
    Service responsible for user profile business logic.
    """

    def __init__(self, user_repository=None):
        self.user_repository = user_repository or UserRepository()

    def get_profile(self, user_id):
        """
        Retrieve a user's profile.

        Returns:
            User object if found, otherwise None.
        """
        return self.user_repository.get_by_id(user_id)

    def update_profile(
        self,
        user_id,
        name,
        bio=None,
        city=None,
        profile_image=None,
    ):
        """
        Update a user's profile information.

        Only editable profile fields are accepted.
        Email, password and role cannot be changed here.
        """

        user = self.user_repository.get_by_id(user_id)

        if user is None:
            return None

        name = name.strip()

        if not name:
            raise ValueError("Name cannot be empty.")

        user.name = name
        user.bio = bio.strip() if bio else None
        user.city = city.strip() if city else None
        user.profile_image = (
            profile_image.strip() if profile_image else None
        )

        return self.user_repository.save(user)
