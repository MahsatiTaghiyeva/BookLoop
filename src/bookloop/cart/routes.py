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
MAX_CART_QUANTITY = 99


def get_cart_key():
    return f"cart_{current_user.id}"


def get_cart():
    stored = session.get(get_cart_key(), [])
    if isinstance(stored, dict):
        return {
            int(listing_id): min(quantity, MAX_CART_QUANTITY)
            for listing_id, quantity in stored.items()
            if listing_id.isascii() and listing_id.isdecimal()
            and type(quantity) is int and quantity > 0
        }
    return dict.fromkeys(stored, 1)


def save_cart(cart):
    # Keep the existing session format for carts with one copy per listing.
    session[get_cart_key()] = (
        {str(listing_id): quantity for listing_id, quantity in cart.items()}
        if any(quantity > 1 for quantity in cart.values())
        else list(cart)
    )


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

    valid_cart = {
        listing_id: quantity
        for listing_id, quantity in cart.items()
        if valid_listing(db.session.get(Listing, listing_id))
    }
    if valid_cart != cart:
        save_cart(valid_cart)
    return valid_cart


def cart_state(cart):
    return {"cart_count": sum(cart.values()), "cart_ids": list(cart)}


@cart_bp.app_context_processor
def inject_cart_count():
    return cart_state(clean_cart() if current_user.is_authenticated else {})


@cart_bp.get("/cart/state")
@login_required
def state():
    response = jsonify(cart_state(clean_cart()))
    response.cache_control.no_store = True
    return response


@cart_bp.route("/cart")
@login_required
def index():
    cart = clean_cart()

    items = [
        db.session.get(Listing, listing_id)
        for listing_id in cart
    ]

    total = sum(
        (item.price * cart[item.id] for item in items),
        Decimal("0.00"),
    )

    return render_template(
        "cart/index.html",
        items=items,
        quantities=cart,
        max_quantity=MAX_CART_QUANTITY,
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
        cart[listing_id] = 1
        save_cart(cart)

    if request.headers.get(
        "X-Requested-With"
    ) == "XMLHttpRequest":

        return jsonify(success=True, **cart_state(cart))

    flash(
        "Book added to your cart.",
        "success",
    )

    return redirect(url_for("cart.index"))


@cart_bp.post("/cart/quantity/<int:listing_id>")
@login_required
def update_quantity(listing_id):
    quantity = request.form.get("quantity", type=int)
    if quantity is None or not 1 <= quantity <= MAX_CART_QUANTITY:
        abort(400)

    cart = clean_cart()
    if listing_id not in cart:
        abort(404)

    cart[listing_id] = quantity
    save_cart(cart)
    return redirect(url_for("cart.index"))


@cart_bp.route(
    "/cart/remove/<int:listing_id>",
    methods=["POST"],
)
@login_required
def remove(listing_id):
    cart = get_cart()

    if listing_id in cart:
        del cart[listing_id]
        save_cart(cart)

    flash(
        "Book removed from your cart.",
        "success",
    )

    return redirect(url_for("cart.index"))


@cart_bp.post("/cart/remove-selected")
@login_required
def remove_selected():
    selected = set(request.form.getlist("listing_ids", type=int))
    cart = get_cart()
    remaining = {
        listing_id: quantity
        for listing_id, quantity in cart.items()
        if listing_id not in selected
    }
    if remaining != cart:
        save_cart(remaining)
        flash("Selected books removed from your cart.", "success")
    return redirect(url_for("cart.index"))


@cart_bp.route(
    "/cart/clear",
    methods=["POST"],
)
@login_required
def clear():
    save_cart({})

    flash(
        "Your cart has been cleared.",
        "success",
    )

    return redirect(url_for("cart.index"))