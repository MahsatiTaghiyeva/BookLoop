from src.book_data import BOOKS


def test_books_not_empty():
    assert len(BOOKS) > 0


def test_unique_book_ids():
    ids = [book["id"] for book in BOOKS]

    assert len(ids) == len(set(ids))


def test_book_prices():
    for book in BOOKS:
        assert isinstance(book["price"], (int, float))
        assert book["price"] >= 0


def test_required_book_fields():
    required_fields = [
        "id",
        "title",
        "author",
        "category",
        "condition",
        "price",
        "cover",
        "description"
    ]

    for book in BOOKS:
        for field in required_fields:
            assert field in book


def test_book_titles_not_empty():
    for book in BOOKS:
        assert book["title"].strip()


def test_book_authors_not_empty():
    for book in BOOKS:
        assert book["author"].strip()


def test_valid_book_ids():
    for book in BOOKS:
        assert isinstance(book["id"], int)
        assert book["id"] > 0


def test_book_cover_filenames():
    for book in BOOKS:
        assert book["cover"].endswith(
            (".jpg", ".jpeg", ".png", ".webp")
        )


def test_book_descriptions_not_empty():
    for book in BOOKS:
        assert book["description"].strip()