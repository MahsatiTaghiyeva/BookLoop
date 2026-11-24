from datetime import datetime, timezone

from sqlalchemy import CheckConstraint, UniqueConstraint

from src.bookloop.extensions import db


class Review(db.Model):

    __tablename__ = "reviews"

    id = db.Column(db.Integer, primary_key=True)

    reviewer_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    reviewed_user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    purchase_request_id = db.Column(
        db.Integer,
        db.ForeignKey("purchase_requests.id"),
        nullable=True
    )

    exchange_request_id = db.Column(
        db.Integer,
        db.ForeignKey("exchange_requests.id"),
        nullable=True
    )

    rating = db.Column(
        db.Integer,
        nullable=False
    )

    comment = db.Column(
        db.Text,
        nullable=True
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    reviewer = db.relationship(
        "User",
        foreign_keys=[reviewer_id]
    )

    reviewed_user = db.relationship(
        "User",
        foreign_keys=[reviewed_user_id]
    )

    purchase_request = db.relationship("PurchaseRequest")
    exchange_request = db.relationship("ExchangeRequest")

    __table_args__ = (
        CheckConstraint(
            "rating BETWEEN 1 AND 5",
            name="check_review_rating"
        ),
        CheckConstraint(
            "reviewer_id != reviewed_user_id",
            name="check_review_different_users"
        ),
        CheckConstraint(
            """
            (purchase_request_id IS NOT NULL AND exchange_request_id IS NULL)
            OR
            (purchase_request_id IS NULL AND exchange_request_id IS NOT NULL)
            """,
            name="check_review_transaction_reference"
        ),
        UniqueConstraint(
            "reviewer_id",
            "purchase_request_id",
            name="uq_review_purchase"
        ),
        UniqueConstraint(
            "reviewer_id",
            "exchange_request_id",
            name="uq_review_exchange"
        ),
    )

    def __repr__(self):
        return f"<Review {self.id}: {self.rating}/5>"
