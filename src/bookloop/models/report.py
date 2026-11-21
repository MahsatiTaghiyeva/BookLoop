from datetime import datetime, timezone

from sqlalchemy import CheckConstraint

from src.bookloop.extensions import db


class Report(db.Model):

    __tablename__ = "reports"

    id = db.Column(db.Integer, primary_key=True)

    reporter_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    reported_user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True,
        index=True
    )

    listing_id = db.Column(
        db.Integer,
        db.ForeignKey("listings.id"),
        nullable=True,
        index=True
    )

    reason = db.Column(
        db.String(100),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=True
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

    reporter = db.relationship(
        "User",
        foreign_keys=[reporter_id]
    )

    reported_user = db.relationship(
        "User",
        foreign_keys=[reported_user_id]
    )

    listing = db.relationship("Listing")

    __table_args__ = (
        CheckConstraint(
            """
            (reported_user_id IS NOT NULL AND listing_id IS NULL)
            OR
            (reported_user_id IS NULL AND listing_id IS NOT NULL)
            """,
            name="check_report_single_target"
        ),
        CheckConstraint(
            "status IN ('pending', 'reviewed', 'resolved', 'dismissed')",
            name="check_report_status"
        ),
    )

    def __repr__(self):
        return f"<Report {self.id}: {self.status}>"
