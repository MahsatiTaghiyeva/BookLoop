from datetime import datetime, timezone

from sqlalchemy import UniqueConstraint

from src.bookloop.extensions import db


class Favorite(db.Model):

    __tablename__ = "favorites"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    listing_id = db.Column(
        db.Integer,
        db.ForeignKey("listings.id"),
        nullable=False,
        index=True
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    user = db.relationship("User")
    listing = db.relationship("Listing")

    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "listing_id",
            name="uq_favorite_user_listing"
        ),
    )

    def __repr__(self):
        return f"<Favorite user={self.user_id} listing={self.listing_id}>"
