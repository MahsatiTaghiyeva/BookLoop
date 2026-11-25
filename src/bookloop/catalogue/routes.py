from datetime import datetime

from flask import (
    abort,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

from flask_login import current_user
from sqlalchemy.exc import IntegrityError

from src.bookloop.extensions import db
from src.bookloop.models import Book, Category, Listing
from src.bookloop.catalogue import catalogue_bp


@catalogue_bp.before_request
def require_admin():
    if not current_user.is_authenticated:
        abort(401)

    if current_user.role != "admin":
        abort(403)


def save_changes():
    try:
        db.session.commit()
        flash("Changes saved successfully.", "success")
        return True

    except IntegrityError:
        db.session.rollback()
        flash("Duplicate or invalid data.", "error")
        return False


@catalogue_bp.route("/manage-catalogue")
def index():
    books = Book.query.order_by(Book.title).all()
    categories = Category.query.order_by(Category.name).all()

    return render_template(
        "catalogue/index.html",
        books=books,
        categories=categories,
    )


@catalogue_bp.route(
    "/manage-catalogue/books/create",
    methods=["GET", "POST"],
)
@catalogue_bp.route(
    "/manage-catalogue/books/<int:book_id>/edit",
    methods=["GET", "POST"],
)
def book_form(book_id=None):
    book = None

    if book_id is not None:
        book = db.session.get(Book, book_id)

        if book is None:
            abort(404)

    categories = Category.query.order_by(Category.name).all()

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        isbn = request.form.get("isbn", "").strip() or None
        publisher = request.form.get("publisher", "").strip() or None

        category_id = request.form.get(
            "category_id", type=int
        )

        year_text = request.form.get(
            "publication_year", ""
        ).strip()

        year = None
        valid_year = True

        if year_text:
            try:
                year = int(year_text)

                if not 1 <= year <= datetime.now().year:
                    valid_year = False

            except ValueError:
                valid_year = False

        category = (
            db.session.get(Category, category_id)
            if category_id is not None
            else None
        )

        if (
            not title
            or len(title) > 200
            or not author
            or len(author) > 150
            or (isbn and len(isbn) > 20)
            or (publisher and len(publisher) > 150)
            or category is None
            or not valid_year
        ):
            flash("Please enter valid book data.", "error")

        else:
            if book is None:
                book = Book()
                db.session.add(book)

            book.title = title
            book.author = author
            book.isbn = isbn
            book.publisher = publisher
            book.publication_year = year
            book.category_id = category_id

            if save_changes():
                return redirect(url_for("catalogue.index"))

    return render_template(
        "catalogue/form.html",
        kind="book",
        item=book,
        categories=categories,
    )


@catalogue_bp.route(
    "/manage-catalogue/categories/create",
    methods=["GET", "POST"],
)
@catalogue_bp.route(
    "/manage-catalogue/categories/<int:category_id>/edit",
    methods=["GET", "POST"],
)
def category_form(category_id=None):
    category = None

    if category_id is not None:
        category = db.session.get(Category, category_id)

        if category is None:
            abort(404)

    if request.method == "POST":
        name = request.form.get("name", "").strip()

        description = request.form.get(
            "description", ""
        ).strip()

        if (
            not name
            or len(name) > 100
            or len(description) > 2000
        ):
            flash("Please enter valid category data.", "error")

        else:
            if category is None:
                category = Category()
                db.session.add(category)

            category.name = name
            category.description = description

            if save_changes():
                return redirect(url_for("catalogue.index"))

    return render_template(
        "catalogue/form.html",
        kind="category",
        item=category,
    )


@catalogue_bp.route(
    "/manage-catalogue/books/<int:book_id>/delete",
    methods=["POST"],
)
def delete_book(book_id):
    book = db.session.get(Book, book_id)

    if book is None:
        abort(404)

    if Listing.query.filter_by(book_id=book.id).first():
        abort(409)

    db.session.delete(book)
    save_changes()

    return redirect(url_for("catalogue.index"))


@catalogue_bp.route(
    "/manage-catalogue/categories/<int:category_id>/delete",
    methods=["POST"],
)
def delete_category(category_id):
    category = db.session.get(Category, category_id)

    if category is None:
        abort(404)

    if Book.query.filter_by(category_id=category.id).first():
        abort(409)

    db.session.delete(category)
    save_changes()

    return redirect(url_for("catalogue.index"))