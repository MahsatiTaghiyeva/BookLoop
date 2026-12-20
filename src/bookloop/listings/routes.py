from src.bookloop.patterns.sorting import ListingSorter

from src.bookloop.services.google_books import (
    search_books,
    save_book_from_google,
    GoogleBooksError,
)
from flask import (
    render_template,
    redirect,
    url_for,
    flash,
    abort,
)
from flask_login import current_user, login_required
from flask import current_app, request

from src.bookloop.extensions import db
from src.bookloop.models import Book, Listing, PurchaseRequest, ExchangeRequest
from src.bookloop.listings import listings_bp
from src.bookloop.listings.forms import ListingForm
from wtforms import SelectChoice
from src.bookloop.models import ListingImage
from src.bookloop.listings.image_service import (
    save_listing_image,
    delete_listing_image,
)

from decimal import Decimal, InvalidOperation
from sqlalchemy import or_
from src.bookloop.models import Category

from sqlalchemy.exc import IntegrityError
from src.bookloop.models import Favorite

@listings_bp.before_request
def protect_listing_routes():
    protected_endpoints = {
        "listings.create",
        "listings.edit",
        "listings.delete",
        "listings.my_listings",
        "listings.upload_image",
        "listings.delete_image",
        "listings.add_favorite",
        "listings.remove_favorite",
        "listings.my_favorites",
    }

    if (
        request.endpoint in protected_endpoints
        and not current_user.is_authenticated
    ):
        if "auth.login" not in current_app.view_functions:
            abort(401)

def populate_book_choices(form):
    books = Book.query.order_by(Book.title).all()

    form.book_id.choices = [
        SelectChoice(
            value=str(book.id),
            label=f"{book.title} - {book.author}",
        )
        for book in books
    ]



def has_open_transaction(listing_id):
    purchase = PurchaseRequest.query.filter(
        PurchaseRequest.listing_id == listing_id,
        PurchaseRequest.status.in_(["pending", "accepted"]),
    ).first()

    exchange = ExchangeRequest.query.filter(
        ExchangeRequest.status.in_(["pending", "accepted"]),
        or_(
            ExchangeRequest.offered_listing_id == listing_id,
            ExchangeRequest.requested_listing_id == listing_id,
        ),
    ).first()

    return purchase is not None or exchange is not None


def can_manage_listing(listing):
    return (
        listing.status == "active"
        and not has_open_transaction(listing.id)
    )


@listings_bp.route("/listings")
def index():
    search = request.args.get("q", "").strip()
    category_id = request.args.get("category", type=int)
    condition = request.args.get("condition", "")
    listing_type = request.args.get("listing_type", "")
    status = request.args.get("status", "active")
    sort = request.args.get("sort", "newest")
    page = request.args.get("page", 1, type=int)

    min_price = request.args.get("min_price", "").strip()
    max_price = request.args.get("max_price", "").strip()

    allowed_conditions = (
        "new",
        "like_new",
        "good",
        "acceptable",
        "poor",
    )

    allowed_types = (
        "for_sale",
        "for_exchange",
        "sale_or_exchange",
    )

    allowed_statuses = (
        "active",
    )

    if status not in allowed_statuses:
        status = "active"

    mine = request.args.get("mine") == "1"
    if mine and not current_user.is_authenticated:
        return redirect(url_for("auth.login", next=request.full_path))

    query = Listing.query.join(Book).filter(Listing.status == status)
    if mine:
        query = query.filter(Listing.seller_id == current_user.id)

    if search:
        pattern = f"%{search}%"

        query = query.filter(
            or_(
                Book.title.ilike(pattern),
                Book.author.ilike(pattern),
                Book.isbn.ilike(pattern),
            )
        )

    if category_id:
        query = query.filter(
            Book.category_id == category_id
        )

    if condition in allowed_conditions:
        query = query.filter(
            Listing.condition == condition
        )

    if listing_type in allowed_types:
        query = query.filter(
            Listing.listing_type == listing_type
        )

    try:
        minimum = Decimal(min_price) if min_price else None
        maximum = Decimal(max_price) if max_price else None

        for value in (minimum, maximum):
            if value is not None:
                if (
                    not value.is_finite()
                    or value < 0
                    or value > Decimal("99999999.99")
                ):
                    raise ValueError

        if (
            minimum is not None
            and maximum is not None
            and minimum > maximum
        ):
            raise ValueError

        if minimum is not None:
            query = query.filter(
                Listing.price >= minimum
            )

        if maximum is not None:
            query = query.filter(
                Listing.price <= maximum
            )

    except (InvalidOperation, ValueError):
        flash("Please enter a valid price range.", "error")

    sorter = ListingSorter(sort)
    sort = sorter.sort
    query = sorter.apply(query)

    pagination = query.paginate(
        page=max(page, 1),
        per_page=12,
        error_out=False,
    )

    categories = Category.query.order_by(
        Category.name
    ).all()

    filters = {
        "q": search,
        "category": category_id or "",
        "condition": condition,
        "listing_type": listing_type,
        "status": status,
        "min_price": min_price,
        "max_price": max_price,
        "sort": sort,
    }

    if mine:
        filters["mine"] = "1"

    return render_template(
        "listings/index.html",
        listings=pagination.items,
        pagination=pagination,
        categories=categories,
        filters=filters,
    )


@listings_bp.route("/listings/<int:listing_id>")
def detail(listing_id):
    listing = db.session.get(Listing, listing_id)

    if listing is None:
        abort(404)

    images = ListingImage.query.filter_by(
        listing_id=listing.id
    ).order_by(
        ListingImage.id
    ).all()

    is_favorite = False

    if current_user.is_authenticated:
        is_favorite = Favorite.query.filter_by(
            user_id=current_user.id,
            listing_id=listing.id,
        ).first() is not None

    return render_template(
        "listings/detail.html",
        listing=listing,
        images=images,
        is_favorite=is_favorite,
        can_manage=can_manage_listing(listing),
    )


@listings_bp.route(
    "/listings/create",
    methods=["GET", "POST"],
)
@login_required
def create():
    form = ListingForm()
    populate_book_choices(form)

    if form.validate_on_submit():
        listing = Listing(
            book_id=form.book_id.data,
            seller_id=current_user.id,
            listing_type=form.listing_type.data,
            condition=form.condition.data,
            price=form.price.data,
            description=(form.description.data or "").strip(),
            status="active",
        )

        db.session.add(listing)
        db.session.commit()

        flash(
            "Listing created successfully!",
            "success",
        )

        return redirect(
            url_for(
                "listings.detail",
                listing_id=listing.id,
            )
        )

    return render_template(
        "listings/create.html",
        form=form,
    )

@listings_bp.route(
    "/listings/<int:listing_id>/edit",
    methods=["GET", "POST"],
)
@login_required
def edit(listing_id):
    listing = db.session.get(Listing, listing_id)

    if listing is None:
        abort(404)

    if listing.seller_id != current_user.id:
        abort(403)

    if not can_manage_listing(listing):
        abort(400)

    form = ListingForm(obj=listing)
    populate_book_choices(form)

    if form.validate_on_submit():
        listing.book_id = form.book_id.data
        listing.listing_type = form.listing_type.data
        listing.condition = form.condition.data
        listing.price = form.price.data
        listing.description = (
            form.description.data or ""
        ).strip()

        db.session.commit()

        flash(
            "Listing updated successfully!",
            "success",
        )

        return redirect(
            url_for(
                "listings.detail",
                listing_id=listing.id,
            )
        )

    return render_template(
        "listings/edit.html",
        form=form,
        listing=listing,
    )

@listings_bp.route(
    "/listings/<int:listing_id>/delete",
    methods=["POST"],
)
@login_required
def delete(listing_id):
    listing = db.session.get(Listing, listing_id)

    if listing is None:
        abort(404)

    if listing.seller_id != current_user.id:
        abort(403)

    if not can_manage_listing(listing):
        abort(400)

    listing.status = "unavailable"

    db.session.commit()

    flash(
        "Listing removed successfully!",
        "success",
    )

    return redirect(
        url_for("listings.my_listings")
    )

@listings_bp.route("/my-listings")
@login_required
def my_listings():
    listings = Listing.query.filter_by(
        seller_id=current_user.id
    ).order_by(
        Listing.created_at.desc()
    ).all()

    return render_template(
        "listings/my_listings.html",
        listings=listings,
        manageable_ids={
            listing.id for listing in listings
            if can_manage_listing(listing)
        },
    )

@listings_bp.route(
    "/listings/<int:listing_id>/images/upload",
    methods=["POST"],
)
@login_required
def upload_image(listing_id):
    listing = db.session.get(Listing, listing_id)

    if listing is None:
        abort(404)

    if listing.seller_id != current_user.id:
        abort(403)

    if not can_manage_listing(listing):
        abort(400)

    if listing.status == "unavailable":
        abort(400)

    image_count = ListingImage.query.filter_by(
        listing_id=listing.id
    ).count()

    if image_count >= 5:
        flash(
            "A listing can have a maximum of 5 images.",
            "error",
        )

        return redirect(
            url_for(
                "listings.detail",
                listing_id=listing.id,
            )
        )

    file = request.files.get("image")

    try:
        image_path = save_listing_image(file)

    except ValueError as error:
        flash(str(error), "error")

        return redirect(
            url_for(
                "listings.detail",
                listing_id=listing.id,
            )
        )

    image = ListingImage(
        listing_id=listing.id,
        image_path=image_path,
    )

    try:
        db.session.add(image)
        db.session.commit()

    except Exception:
        db.session.rollback()
        delete_listing_image(image_path)
        raise

    flash("Image uploaded successfully!", "success")

    return redirect(
        url_for(
            "listings.detail",
            listing_id=listing.id,
        )
    )


@listings_bp.route(
    "/listings/images/<int:image_id>/delete",
    methods=["POST"],
)
@login_required
def delete_image(image_id):
    image = db.session.get(ListingImage, image_id)

    if image is None:
        abort(404)

    listing = db.session.get(
        Listing,
        image.listing_id,
    )

    if listing is None:
        abort(404)

    if listing.seller_id != current_user.id:
        abort(403)

    if not can_manage_listing(listing):
        abort(400)

    listing_id = listing.id
    image_path = image.image_path

    db.session.delete(image)
    db.session.commit()

    try:
        delete_listing_image(image_path)
    except (OSError, ValueError):
        current_app.logger.exception(
            "Could not remove listing image file."
        )

    flash("Image deleted successfully!", "success")

    return redirect(
        url_for(
            "listings.detail",
            listing_id=listing_id,
        )
    )

@listings_bp.route(
    "/listings/<int:listing_id>/favorite",
    methods=["POST"],
)
@login_required
def add_favorite(listing_id):
    listing = db.session.get(Listing, listing_id)

    if listing is None:
        abort(404)

    if listing.status != "active":
        abort(400)

    existing = Favorite.query.filter_by(
        user_id=current_user.id,
        listing_id=listing.id,
    ).first()

    if existing is None:
        favorite = Favorite(
            user_id=current_user.id,
            listing_id=listing.id,
        )

        try:
            db.session.add(favorite)
            db.session.commit()

            flash("Listing added to favorites.", "success")

        except IntegrityError:
            db.session.rollback()

            flash("Listing is already in favorites.", "info")

    else:
        flash("Listing is already in favorites.", "info")

    return redirect(
        url_for(
            "listings.detail",
            listing_id=listing.id,
        )
    )


@listings_bp.route(
    "/listings/<int:listing_id>/favorite/remove",
    methods=["POST"],
)
@login_required
def remove_favorite(listing_id):
    favorite = Favorite.query.filter_by(
        user_id=current_user.id,
        listing_id=listing_id,
    ).first()

    if favorite is None:
        abort(404)

    db.session.delete(favorite)
    db.session.commit()

    flash("Listing removed from favorites.", "success")

    return redirect(
        url_for("listings.my_favorites")
    )


@listings_bp.route("/my-favorites")
@login_required
def my_favorites():
    favorites = Favorite.query.filter_by(
        user_id=current_user.id
    ).order_by(
        Favorite.created_at.desc(),
        Favorite.id.desc(),
    ).all()

    return render_template(
        "listings/favorites.html",
        favorites=favorites,
    )
@listings_bp.route("/listings/api/books/search", methods=["GET"])
@login_required
def search_google_books():
    """Search Google Books through the BookLoop backend."""

    query = request.args.get("q", "").strip()

    if not query:
        return {
            "success": False,
            "message": "Please enter a book title, author, or ISBN.",
            "books": [],
        }, 400

    try:
        books = search_books(query, max_results=10)

        return {
            "success": True,
            "books": books,
        }, 200

    except GoogleBooksError:
        current_app.logger.exception(
            "Google Books search failed."
        )

        return {
            "success": False,
            "message": "Book search is temporarily unavailable.",
            "books": [],
        }, 503

@listings_bp.route(
    "/listings/api/books/import",
    methods=["POST"],
)
@login_required
def import_google_book():
    """Save a selected Google Books result into BookLoop."""

    google_book = request.get_json(silent=True)

    if not isinstance(google_book, dict):
        return {
            "success": False,
            "message": "Invalid book information.",
        }, 400

    try:
        book = save_book_from_google(google_book)

        db.session.commit()

        return {
            "success": True,
            "message": "Book added successfully.",
            "book_id": book.id,
            "title": book.title,
            "author": book.author,
        }, 201

    except ValueError as error:
        db.session.rollback()

        return {
            "success": False,
            "message": str(error),
        }, 400

    except GoogleBooksError as error:
        db.session.rollback()

        return {
            "success": False,
            "message": str(error),
        }, 400

    except IntegrityError:
        db.session.rollback()

        current_app.logger.exception(
            "Database integrity error while importing a book."
        )

        return {
            "success": False,
            "message": "This book could not be saved. Please try again.",
        }, 409

    except Exception:
        db.session.rollback()

        current_app.logger.exception(
            "Unexpected error while importing a Google Books result."
        )

        return {
            "success": False,
            "message": "An unexpected error occurred.",
        }, 500