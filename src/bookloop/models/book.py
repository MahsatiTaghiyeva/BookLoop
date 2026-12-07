from src.bookloop.extensions import db


class Book(db.Model):

    __tablename__ = "books"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    title = db.Column(
        db.String(200),
        nullable=False,
        index=True
    )

    author = db.Column(
        db.String(150),
        nullable=False,
        index=True
    )

    isbn = db.Column(
        db.String(20),
        unique=True,
        nullable=True,
        index=True
    )

    publisher = db.Column(
        db.String(150),
        nullable=True
    )

    publication_year = db.Column(
        db.Integer,
        nullable=True
    )

    summary = db.Column(db.Text, nullable=True)

    category_id = db.Column(
        db.Integer,
        db.ForeignKey("categories.id"),
        nullable=False
    )

    category = db.relationship(
        "Category",
        back_populates="books"
    )

    listings = db.relationship(
        "Listing",
        back_populates="book",
        lazy=True
    )

    def __repr__(self):
        return f"<Book {self.title}>"