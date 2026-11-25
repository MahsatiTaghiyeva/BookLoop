import pytest
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

from src.bookloop.models.book import Book


def test_sqlite_foreign_keys_are_enabled(database):
    result = database.session.execute(
        text("PRAGMA foreign_keys")
    ).scalar()

    assert result == 1


def test_database_rejects_invalid_book_category(database):
    invalid_book = Book(
        title="Test Book",
        author="Test Author",
        category_id=999999
    )

    database.session.add(invalid_book)

    with pytest.raises(IntegrityError):
        database.session.commit()

    database.session.rollback()
