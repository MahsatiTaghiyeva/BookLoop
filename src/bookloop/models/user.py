from datetime import datetime, timezone

from flask_login import UserMixin
from sqlalchemy import CheckConstraint
from werkzeug.security import (
    check_password_hash,
    generate_password_hash,
)

from src.bookloop.extensions import db


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(
        db.String(100),
        nullable=False,
    )

    email = db.Column(
        db.String(150),
        unique=True,
        nullable=False,
        index=True,
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False,
    )

    role = db.Column(
        db.String(20),
        nullable=False,
        default="user",
    )

    profile_image = db.Column(
        db.String(255),
        nullable=True,
    )

    bio = db.Column(
        db.Text,
        nullable=True,
    )

    city = db.Column(
        db.String(100),
        nullable=True,
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    listings = db.relationship(
        "Listing",
        back_populates="seller",
        lazy=True,
    )

    __table_args__ = (
        CheckConstraint(
            "role IN ('user', 'admin')",
            name="check_user_role",
        ),
    )

    def set_password(self, password):
        """Generate and store a secure password hash."""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Verify a password against its stored hash."""
        return check_password_hash(
            self.password_hash,
            password,
        )

    def __repr__(self):
        """Return a readable representation of the user."""
        return f"<User {self.email}>"