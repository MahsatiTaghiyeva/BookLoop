import json
import os
import re
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from src.bookloop.extensions import db
from src.bookloop.models import Book, Category


GOOGLE_BOOKS_API_URL = (
    "https://www.googleapis.com/books/v1/volumes"
)


class GoogleBooksError(Exception):
    """Raised when a Google Books API request fails."""


CATEGORY_MAPPING = {
    "Computer Science": [
        "computer",
        "programming",
        "software",
        "coding",
        "database",
        "data processing",
        "information technology",
    ],
    "Mathematics": [
        "mathematics",
        "math",
        "algebra",
        "calculus",
        "geometry",
        "statistics",
    ],
    "Engineering": [
        "engineering",
        "mechanical engineering",
        "electrical engineering",
        "civil engineering",
    ],
    "Physics": [
        "physics",
        "quantum",
        "mechanics",
        "astronomy",
    ],
    "Economics": [
        "economics",
        "economic",
        "macroeconomics",
        "microeconomics",
    ],
    "Business": [
        "business",
        "management",
        "entrepreneurship",
        "marketing",
    ],
    "Fantasy": [
        "fantasy",
        "epic fantasy",
        "science fiction",
    ],
    "Classics": [
        "classics",
        "classic literature",
        "literature",
        "poetry",
        "drama",
    ],
}


def _extract_isbn(identifiers):
    """Extract ISBN-13 and ISBN-10 from Google's identifiers."""

    isbn_13 = None
    isbn_10 = None

    for identifier in identifiers or []:
        identifier_type = identifier.get("type")
        value = identifier.get("identifier")

        if identifier_type == "ISBN_13":
            isbn_13 = value
        elif identifier_type == "ISBN_10":
            isbn_10 = value

    return isbn_13, isbn_10


def _normalize_book(item):
    """Convert a Google Books result into a consistent dictionary."""

    volume_info = item.get("volumeInfo", {})

    isbn_13, isbn_10 = _extract_isbn(
        volume_info.get("industryIdentifiers", [])
    )

    image_links = volume_info.get("imageLinks", {})

    cover_url = (
        image_links.get("thumbnail")
        or image_links.get("smallThumbnail")
    )

    if cover_url:
        cover_url = cover_url.replace(
            "http://", "https://", 1
        )

    return {
        "google_books_id": item.get("id"),
        "title": volume_info.get("title", "Unknown title"),
        "subtitle": volume_info.get("subtitle"),
        "authors": volume_info.get("authors", []),
        "author": ", ".join(
            volume_info.get("authors", [])
        ) or "Unknown author",
        "publisher": volume_info.get("publisher"),
        "published_date": volume_info.get("publishedDate"),
        "description": volume_info.get("description"),
        "isbn_13": isbn_13,
        "isbn_10": isbn_10,
        "page_count": volume_info.get("pageCount"),
        "categories": volume_info.get("categories", []),
        "language": volume_info.get("language"),
        "cover_url": cover_url,
        "preview_link": volume_info.get("previewLink"),
    }


def search_books(query, max_results=10):
    """
    Search Google Books.

    Returns a list of normalized book dictionaries.
    """

    query = (query or "").strip()

    if not query:
        raise ValueError(
            "Please enter a book title, author, or ISBN."
        )

    max_results = max(1, min(int(max_results), 40))

    params = {
        "q": query,
        "maxResults": max_results,
        "printType": "books",
        "orderBy": "relevance",
    }

    api_key = os.getenv("GOOGLE_BOOKS_API_KEY")

    if api_key:
        params["key"] = api_key

    url = (
        f"{GOOGLE_BOOKS_API_URL}?"
        f"{urlencode(params)}"
    )

    request = Request(
        url,
        headers={"User-Agent": "BookLoop/1.0"},
    )

    try:
        with urlopen(request, timeout=10) as response:
            data = json.loads(
                response.read().decode("utf-8")
            )

    except HTTPError as error:
        raise GoogleBooksError(
            f"Google Books returned HTTP {error.code}."
        ) from error

    except URLError as error:
        raise GoogleBooksError(
            "Could not connect to Google Books."
        ) from error

    except (TimeoutError, OSError) as error:
        raise GoogleBooksError(
            "The Google Books request timed out."
        ) from error

    except json.JSONDecodeError as error:
        raise GoogleBooksError(
            "Google Books returned an invalid response."
        ) from error

    items = data.get("items", [])

    return [
        _normalize_book(item)
        for item in items
        if item.get("volumeInfo", {}).get("title")
    ]


def _get_category(google_categories):
    """
    Match Google Books categories to BookLoop categories.

    Returns the existing 'Other' category if no match is found.
    """

    category_text = " ".join(
        google_categories or []
    ).lower()

    selected_category = "Other"

    for bookloop_category, keywords in CATEGORY_MAPPING.items():
        if any(
            keyword in category_text
            for keyword in keywords
        ):
            selected_category = bookloop_category
            break

    category = Category.query.filter_by(
        name=selected_category
    ).first()

    if category is None:
        raise GoogleBooksError(
            f"BookLoop category '{selected_category}' "
            "does not exist. Please seed the database."
        )

    return category


def _extract_publication_year(published_date):
    """Extract a four-digit publication year."""

    if not published_date:
        return None

    match = re.search(r"\b\d{4}\b", published_date)

    if match:
        return int(match.group())

    return None


def save_book_from_google(google_book):
    """
    Save a selected Google Books result into BookLoop.

    Duplicate detection:
    1. ISBN-13 or ISBN-10, when available.
    2. Title and author, when ISBN is unavailable.

    Returns the existing or newly created Book object.

    The caller is responsible for committing the transaction.
    """

    title = (google_book.get("title") or "").strip()
    author = (google_book.get("author") or "").strip()

    if not title or not author:
        raise ValueError(
            "Book title and author are required."
        )

    isbn = (
        google_book.get("isbn_13")
        or google_book.get("isbn_10")
    )

    if isbn:
        existing_book = Book.query.filter_by(
            isbn=isbn
        ).first()

        if existing_book:
            return existing_book

    else:
        existing_book = Book.query.filter(
            db.func.lower(Book.title) == title.lower(),
            db.func.lower(Book.author) == author.lower(),
        ).first()

        if existing_book:
            return existing_book

    category = _get_category(
        google_book.get("categories", [])
    )

    book = Book(
        title=title[:200],
        author=author[:150],
        isbn=isbn[:20] if isbn else None,
        publisher=(
            google_book.get("publisher") or ""
        )[:150] or None,
        publication_year=_extract_publication_year(
            google_book.get("published_date")
        ),
        category_id=category.id,
    )

    db.session.add(book)
    db.session.flush()

    return book