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
from src.bookloop.models import Book, Listing
from src.bookloop.listings import listings_bp
from src.bookloop.listings.forms import ListingForm

@listings_bp.before_request
def protect_listing_routes():
    protected_endpoints = {
        "listings.create",
        "listings.edit",
        "listings.delete",
        "listings.my_listings",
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
        (book.id, f"{book.title} - {book.author}")
        for book in books
    ]


@listings_bp.route("/listings")
def index():
    listings = Listing.query.filter_by(
        status="active"
    ).order_by(
        Listing.created_at.desc()
    ).all()

    return render_template(
        "listings/index.html",
        listings=listings,
    )


@listings_bp.route("/listings/<int:listing_id>")
def detail(listing_id):
    listing = db.session.get(Listing, listing_id)

    if listing is None:
        abort(404)

    return render_template(
        "listings/detail.html",
        listing=listing,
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
    )