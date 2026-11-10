
from flask import Blueprint, render_template, request, abort
from src.book_data import BOOKS

books_bp = Blueprint("books", __name__)


@books_bp.route("/books")
def explore_books():
    search_query = request.args.get("q", "").strip().lower()

    filtered_books = [
        book for book in BOOKS
        if search_query in book["title"].lower()
        or search_query in book["author"].lower()
    ]

    return render_template(
        "books/explore.html",
        books=filtered_books,
        search_query=search_query
    )


@books_bp.route("/books/<int:book_id>")
def book_details(book_id):
    selected_book = next(
        (book for book in BOOKS if book["id"] == book_id),
        None
    )

    if selected_book is None:
        abort(404)

    return render_template(
        "books/detail.html",
        book=selected_book
    )
