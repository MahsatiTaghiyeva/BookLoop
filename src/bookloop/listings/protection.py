from flask import abort, request
from flask_login import current_user

from src.bookloop.extensions import db
from src.bookloop.models import Listing
from src.bookloop.listings import listings_bp


@listings_bp.before_request
def protect_listing_status():
    protected_actions = {
        "listings.edit",
        "listings.delete",
    }

    if request.endpoint not in protected_actions:
        return

    if not current_user.is_authenticated:
        return

    listing_id = (request.view_args or {}).get("listing_id")

    if listing_id is None:
        return

    listing = db.session.get(Listing, listing_id)

    if listing is None:
        abort(404)

    if listing.seller_id != current_user.id:
        abort(403)

    if listing.status != "active":
        abort(409)