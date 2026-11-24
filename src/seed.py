from src.bookloop import create_app
from src.bookloop.extensions import db
from src.bookloop.models import Book, Category


def seed_database():
    categories = [
        "Computer Science",
        "Mathematics",
        "Engineering",
        "Physics",
        "Economics",
        "Business",
        "Classics",
        "Fantasy",
        "Other",
    ]

    for name in categories:
        existing_category = Category.query.filter_by(
            name=name
        ).first()

        if existing_category is None:
            db.session.add(Category(name=name))

    db.session.flush()

    books = [
        {
            "title": "The Little Prince",
            "author": "Antoine de Saint-Exupéry",
            "category": "Classics",
        },
        {
            "title": "Harry Potter and the Philosopher's Stone",
            "author": "J.K. Rowling",
            "category": "Fantasy",
        },
        {
            "title": "The Hobbit",
            "author": "J.R.R. Tolkien",
            "category": "Fantasy",
        },
    ]

    for book_data in books:
        existing_book = Book.query.filter_by(
            title=book_data["title"],
            author=book_data["author"],
        ).first()

        if existing_book is None:
            category = Category.query.filter_by(
                name=book_data["category"]
            ).one()

            book = Book(
                title=book_data["title"],
                author=book_data["author"],
                category_id=category.id,
            )

            db.session.add(book)

    db.session.commit()

    print("Database seeded successfully!")
    print(f"Categories: {Category.query.count()}")
    print(f"Books: {Book.query.count()}")


if __name__ == "__main__":
    app = create_app()

    with app.app_context():
        seed_database()