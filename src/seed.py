import os
import secrets
from decimal import Decimal

from src.bookloop import create_app
from src.bookloop.extensions import db
from src.bookloop.services.catalogue_summaries import DEFAULT_BOOK_SUMMARIES
from src.bookloop.services.reader_categories import ensure_reader_categories
from src.bookloop.models import (
    Book,
    Category,
    Listing,
    User,
)


def seed_database():
    categories = [
        "Computer Science",
        "Mathematics",
        "Engineering",
        "Physics",
        "Economics",
        "Business",
        "Other",
    ]

    for name in categories:
        category = Category.query.filter_by(
            name=name
        ).first()

        if category is None:
            db.session.add(Category(name=name))

    ensure_reader_categories(db.session)
    db.session.flush()

    books = [
        (
            "The Little Prince",
            "Antoine de Saint-Exupéry",
            "Classics",
            "9780156012195",
            "12.00",
        ),
        (
            "Harry Potter and the Philosopher's Stone",
            "J.K. Rowling",
            "Fantasy",
            "9780747532699",
            "18.00",
        ),
        (
            "The Hobbit",
            "J.R.R. Tolkien",
            "Fantasy",
            "9780547928227",
            "15.00",
        ),
        (
            "Pride and Prejudice",
            "Jane Austen",
            "Classics",
            "9780141439518",
            "10.00",
        ),
        (
            "1984",
            "George Orwell",
            "Classics",
            "9780451524935",
            "14.00",
        ),
        (
            "Clean Code",
            "Robert C. Martin",
            "Computer Science",
            "9780132350884",
            "35.00",
        ),
        (
            "The Pragmatic Programmer",
            "David Thomas and Andrew Hunt",
            "Computer Science",
            "9780135957059",
            "40.00",
        ),
        (
            "The Great Gatsby",
            "F. Scott Fitzgerald",
            "Classics",
            "9780743273565",
            "11.00",
        ),
        (
            "To Kill a Mockingbird",
            "Harper Lee",
            "Classics",
            "9780061120084",
            "13.00",
        ),
        (
            "Dune",
            "Frank Herbert",
            "Science Fiction",
            "9780441172719",
            "22.00",
        ),
        (
            "Fahrenheit 451",
            "Ray Bradbury",
            "Science Fiction",
            "9781451673319",
            "14.00",
        ),
        (
            "The Alchemist",
            "Paulo Coelho",
            "Fiction",
            "9780062315007",
            "12.00",
        ),
        (
            "The Book Thief",
            "Markus Zusak",
            "Fiction",
            "9780375842207",
            "16.00",
        ),
        (
            "Atomic Habits",
            "James Clear",
            "Personal Development",
            "9780735211292",
            "20.00",
        ),
        (
            "Deep Work",
            "Cal Newport",
            "Personal Development",
            "9781455586691",
            "19.00",
        ),
        (
            "The Psychology of Money",
            "Morgan Housel",
            "Psychology",
            "9780857197689",
            "18.00",
        ),
    ]

    seeded_books = []

    for title, author, category_name, isbn, price in books:
        book = Book.query.filter_by(isbn=isbn).first()

        if book is None:
            book = Book.query.filter_by(
                title=title,
                author=author,
            ).first()

        if book is None:
            category = Category.query.filter_by(
                name=category_name
            ).one()

            book = Book(
                title=title,
                author=author,
                isbn=isbn,
                category_id=category.id,
                summary=DEFAULT_BOOK_SUMMARIES.get(isbn),
            )

            db.session.add(book)

        elif not book.isbn:
            book.isbn = isbn

        seeded_books.append((book, price))

    db.session.flush()

    if os.environ.get("SEED_DEMO_DATA", "").lower() == "true":

        seller = User.query.filter_by(
            email="demo-seller@example.com"
        ).first()

        if seller is None:
            seller = User(
                name="BookLoop Demo",
                email="demo-seller@example.com",
                role="user",
            )

            seller.set_password(
                secrets.token_urlsafe(32)
            )

            db.session.add(seller)
            db.session.flush()

        for book, price in seeded_books:
            existing_listing = Listing.query.filter_by(
                book_id=book.id,
                seller_id=seller.id,
            ).first()

            if existing_listing is None:
                listing = Listing(
                    book_id=book.id,
                    seller_id=seller.id,
                    listing_type="sale_or_exchange",
                    condition="like_new",
                    price=Decimal(price),
                    description=(
                        "Sample listing for BookLoop demonstration."
                    ),
                    status="active",
                )

                db.session.add(listing)

    db.session.commit()

    print("Database seeded successfully!")
    print(f"Categories: {Category.query.count()}")
    print(f"Books: {Book.query.count()}")
    print(f"Listings: {Listing.query.count()}")


if __name__ == "__main__":
    app = create_app()

    with app.app_context():
        seed_database()