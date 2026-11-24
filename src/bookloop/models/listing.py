from datetime import datetime, timezone

from sqlalchemy import CheckConstraint

from src.bookloop.extensions import db


class Listing(db.Model):

    __tablename__ = "listings"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    book_id = db.Column(
        db.Integer,
        db.ForeignKey("books.id"),
        nullable=False,
        index=True
    )

    seller_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    listing_type = db.Column(
        db.String(30),
        nullable=False
    )

    condition = db.Column(
        db.String(30),
        nullable=False
    )

    price = db.Column(
        db.Numeric(10, 2),
        nullable=True
    )

    description = db.Column(
        db.Text,
        nullable=True
    )

    status = db.Column(
        db.String(30),
        nullable=False,
        default="active",
        index=True
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    updated_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc)
    )

    book = db.relationship(
        "Book",
        back_populates="listings"
    )

    seller = db.relationship(
        "User",
        back_populates="listings"
    )

    __table_args__ = (
        CheckConstraint(
            "listing_type IN ('for_sale', 'for_exchange', 'sale_or_exchange')",
            name="check_listing_type"
        ),
        CheckConstraint(
            "condition IN ('new', 'like_new', 'good', 'acceptable', 'poor')",
            name="check_listing_condition"
        ),
        CheckConstraint(
            "status IN ('active', 'reserved', 'sold', 'exchanged', 'unavailable')",
            name="check_listing_status"
        ),
        CheckConstraint(
            """
            (
                listing_type IN ('for_sale', 'sale_or_exchange')
                AND price IS NOT NULL
                AND price > 0
            )
            OR
            (
                listing_type = 'for_exchange'
                AND price IS NULL
            )
            """,
            name="check_listing_price"
        ),
    )

    def __repr__(self):
        return f"<Listing {self.id}: {self.book_id}>"