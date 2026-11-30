from flask import Blueprint, render_template, request, abort
from sqlalchemy import or_

from src.bookloop.extensions import db
from src.bookloop.models import Book, Category

books_bp = Blueprint("books", __name__)


@books_bp.route("/books")
def explore_books():
    search_query = request.args.get("q", "").strip()
    category_id = request.args.get("category", type=int)

    query = Book.query

    if search_query:
        search_pattern = f"%{search_query}%"

        query = query.filter(
            or_(
                Book.title.ilike(search_pattern),
                Book.author.ilike(search_pattern),
                Book.isbn.ilike(search_pattern),
            )
        )

    if category_id is not None:
        query = query.filter(
            Book.category_id == category_id
        )

    books = query.order_by(Book.title).all()
    categories = Category.query.order_by(Category.name).all()

    return render_template(
        "books/explore.html",
        books=books,
        categories=categories,
        search_query=search_query,
        selected_category=category_id,
    )


@books_bp.route("/books/<int:book_id>")
def book_details(book_id):
    book = db.session.get(Book, book_id)

    if book is None:
        abort(404)

    return render_template(
        "books/detail.html",
        book=book,
    )