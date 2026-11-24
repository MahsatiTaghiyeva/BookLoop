from datetime import datetime, timezone

from sqlalchemy import CheckConstraint

from src.bookloop.extensions import db


class PurchaseRequest(db.Model):

    __tablename__ = "purchase_requests"

    id = db.Column(db.Integer, primary_key=True)

    listing_id = db.Column(
        db.Integer,
        db.ForeignKey("listings.id"),
        nullable=False,
        index=True
    )

    buyer_id = db.Column(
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

    listing = db.relationship("Listing")
    buyer = db.relationship("User")

    __table_args__ = (
        CheckConstraint(
            "status IN ('pending', 'accepted', 'rejected', 'cancelled', 'completed')",
            name="check_purchase_request_status"
        ),
    )

    def __repr__(self):
        return f"<PurchaseRequest {self.id}: {self.status}>"
