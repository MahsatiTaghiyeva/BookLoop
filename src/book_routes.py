from flask import Blueprint, abort, current_app, render_template, request, url_for
from sqlalchemy import func, or_
from sqlalchemy.orm import joinedload

from src.bookloop.extensions import db
from src.bookloop.models import Book, Category, Listing
from src.bookloop.services import open_library as library

books_bp = Blueprint("books", __name__)


def matching_books(query, search_query):
    if not search_query:
        return query
    pattern = f"%{search_query}%"
    return query.filter(
        or_(Book.title.ilike(pattern), Book.author.ilike(pattern), Book.isbn.ilike(pattern))
    )


@books_bp.route("/books")
def explore_books():
    search_query = request.args.get("q", "").strip()
    category_id = request.args.get("category", type=int)
    sort = request.args.get("sort", "title")
    ordering = {
        "title": (Book.title.asc(), Book.id.asc()),
        "author": (Book.author.asc(), Book.title.asc(), Book.id.asc()),
        "newest": (Book.id.desc(),),
    }
    if sort not in ordering:
        sort = "title"

    query = matching_books(Book.query.options(joinedload(Book.category)), search_query)

    if category_id is not None:
        query = query.filter(
            Book.category_id == category_id
        )

    pagination = query.order_by(*ordering[sort]).paginate(per_page=16, error_out=False)
    counts = dict(
        db.session.query(Listing.book_id, func.count(Listing.id))
        .filter(Listing.status == "active", Listing.book_id.in_([book.id for book in pagination.items]))
        .group_by(Listing.book_id)
        .all()
    )
    categories = Category.query.order_by(Category.name).all()

    return render_template(
        "books/explore.html",
        books=pagination.items,
        pagination=pagination,
        counts=counts,
        sort=sort,
        categories=categories,
        search_query=search_query,
        selected_category=category_id,
    )


@books_bp.get("/books/suggestions")
def suggestions():
    search_query = request.args.get("q", "").strip()
    if not 2 <= len(search_query) <= 160:
        return {"books": []}

    books = (
        matching_books(db.session.query(Book.id, Book.title, Book.author), search_query)
        .order_by(Book.title, Book.id)
        .limit(6)
        .all()
    )
    return {
        "books": [
            {
                "title": book.title,
                "author": book.author,
                "url": url_for("books.book_details", book_id=book.id),
            }
            for book in books
        ]
    }


@books_bp.get("/books/open-library")
def open_library():
    search_query = request.args.get("q", "").strip()[:160]
    results = []
    unavailable = False
    if search_query:
        try:
            results = library.search_books(search_query)
        except library.OpenLibraryError:
            current_app.logger.warning("Open Library search is unavailable.")
            unavailable = True
    return render_template(
        "books/open_library.html",
        search_query=search_query,
        results=results,
        unavailable=unavailable,
    )


@books_bp.route("/books/<int:book_id>")
def book_details(book_id):
    book = db.session.get(Book, book_id)

    if book is None:
        abort(404)
    active_listings = (
        Listing.query.options(joinedload(Listing.seller))
        .filter_by(book_id=book.id, status="active")
        .order_by(Listing.created_at.desc(), Listing.id.desc())
        .all()
    )

    return render_template(
        "books/detail.html",
        book=book,
        active_listings=active_listings,
    )
