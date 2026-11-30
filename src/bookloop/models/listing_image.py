from src.bookloop.extensions import db


class ListingImage(db.Model):

    __tablename__ = "listing_images"

    id = db.Column(db.Integer, primary_key=True)

    listing_id = db.Column(
        db.Integer,
        db.ForeignKey("listings.id"),
        nullable=False,
        index=True
    )

    image_path = db.Column(
        db.String(255),
        nullable=False
    )

    listing = db.relationship("Listing")

    def __repr__(self):
        return f"<ListingImage {self.id}>"
