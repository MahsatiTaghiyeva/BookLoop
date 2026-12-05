from decimal import Decimal

from flask import (
    render_template,
    redirect,
    url_for,
    session,
    flash,
    abort,
    request,
    jsonify,
)
from flask_login import login_required, current_user

from src.bookloop.cart import cart_bp
from src.bookloop.extensions import db
from src.bookloop.models import Listing


SALE_TYPES = ("for_sale", "sale_or_exchange")


def get_cart_key():
    return f"cart_{current_user.id}"


def get_cart():
    cart = session.get(get_cart_key(), [])

    # Support sessions from the experimental quantity version.
    if isinstance(cart, dict):
        return [int(item_id) for item_id in cart]

    return cart


def save_cart(cart):
    session[get_cart_key()] = cart
    session.modified = True


def valid_listing(listing):
    return (
        listing is not None
        and listing.status == "active"
        and listing.listing_type in SALE_TYPES
        and listing.price is not None
        and listing.seller_id != current_user.id
    )


def clean_cart():
    cart = get_cart()

    valid_ids = [
        listing_id
        for listing_id in cart
        if valid_listing(
            db.session.get(Listing, listing_id)
        )
    ]

    valid_ids = list(dict.fromkeys(valid_ids))

    if valid_ids != cart:
        save_cart(valid_ids)

    return valid_ids


@cart_bp.app_context_processor
def inject_cart_count():
    if not current_user.is_authenticated:
        return {
            "cart_count": 0,
            "cart_ids": [],
        }

    cart = clean_cart()

    return {
        "cart_count": len(cart),
        "cart_ids": cart,
    }


@cart_bp.route("/cart")
@login_required
def index():
    cart = clean_cart()

    items = [
        db.session.get(Listing, listing_id)
        for listing_id in cart
    ]

    total = sum(
        (item.price for item in items),
        Decimal("0.00"),
    )

    return render_template(
        "cart/index.html",
        items=items,
        total=total,
    )


@cart_bp.route(
    "/cart/add/<int:listing_id>",
    methods=["POST"],
)
@login_required
def add(listing_id):
    listing = db.session.get(Listing, listing_id)

    if listing is None:
        abort(404)

    if not valid_listing(listing):
        abort(400)

    cart = clean_cart()

    if listing_id not in cart:
        cart.append(listing_id)
        save_cart(cart)

    if request.headers.get(
        "X-Requested-With"
    ) == "XMLHttpRequest":

        return jsonify(
            success=True,
            cart_count=len(cart),
        )

    flash(
        "Book added to your cart.",
        "success",
    )

    return redirect(url_for("cart.index"))


@cart_bp.route(
    "/cart/remove/<int:listing_id>",
    methods=["POST"],
)
@login_required
def remove(listing_id):
    cart = get_cart()

    if listing_id in cart:
        cart.remove(listing_id)
        save_cart(cart)

    flash(
        "Book removed from your cart.",
        "success",
    )

    return redirect(url_for("cart.index"))


@cart_bp.route(
    "/cart/clear",
    methods=["POST"],
)
@login_required
def clear():
    save_cart([])

    flash(
        "Your cart has been cleared.",
        "success",
    )

    return redirect(url_for("cart.index"))