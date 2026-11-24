from datetime import datetime, timezone

from sqlalchemy import CheckConstraint

from src.bookloop.extensions import db


class ExchangeRequest(db.Model):

    __tablename__ = "exchange_requests"

    id = db.Column(db.Integer, primary_key=True)

    offered_listing_id = db.Column(
        db.Integer,
        db.ForeignKey("listings.id"),
        nullable=False,
        index=True
    )

    requested_listing_id = db.Column(
        db.Integer,
        db.ForeignKey("listings.id"),
        nullable=False,
        index=True
    )

    proposer_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    receiver_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    status = db.Column(
        db.String(20),
        nullable=False,
        default="pending",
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

    offered_listing = db.relationship(
        "Listing",
        foreign_keys=[offered_listing_id]
    )

    requested_listing = db.relationship(
        "Listing",
        foreign_keys=[requested_listing_id]
    )

    proposer = db.relationship(
        "User",
        foreign_keys=[proposer_id]
    )

    receiver = db.relationship(
        "User",
        foreign_keys=[receiver_id]
    )

    __table_args__ = (
        CheckConstraint(
            "offered_listing_id != requested_listing_id",
            name="check_different_exchange_listings"
        ),
        CheckConstraint(
            "proposer_id != receiver_id",
            name="check_different_exchange_users"
        ),
        CheckConstraint(
            "status IN ('pending', 'accepted', 'rejected', 'cancelled', 'completed')",
            name="check_exchange_request_status"
        ),
    )

    def __repr__(self):
        return f"<ExchangeRequest {self.id}: {self.status}>"
