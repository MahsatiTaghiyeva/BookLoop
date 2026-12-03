from flask import (
    render_template,
    redirect,
    url_for,
    flash,
    abort,
    request,
    current_app,
)

from flask_login import current_user, login_required
from sqlalchemy import or_, update

from src.bookloop.extensions import db
from src.bookloop.models import Listing, ExchangeRequest
from src.bookloop.exchanges import exchanges_bp
from src.bookloop.patterns.observer import exchange_publisher


EXCHANGE_TYPES = (
    "for_exchange",
    "sale_or_exchange",
)


@exchanges_bp.before_request
def protect_exchange_routes():
    if not current_user.is_authenticated:
        if "auth.login" not in current_app.view_functions:
            abort(401)


def exchangeable(listing):
    return (
        listing.status == "active"
        and listing.listing_type in EXCHANGE_TYPES
    )


@exchanges_bp.route(
    "/exchanges/create/<int:listing_id>",
    methods=["GET", "POST"],
)
@login_required
def create(listing_id):
    requested = db.session.get(Listing, listing_id)

    if requested is None:
        abort(404)

    if requested.seller_id == current_user.id:
        abort(400)

    if not exchangeable(requested):
        abort(400)

    offered_listings = Listing.query.filter(
        Listing.seller_id == current_user.id,
        Listing.status == "active",
        Listing.listing_type.in_(EXCHANGE_TYPES),
    ).order_by(Listing.id.desc()).all()

    if request.method == "POST":
        offered_id = request.form.get(
            "offered_listing_id",
            type=int,
        )

        offered = (
            db.session.get(Listing, offered_id)
            if offered_id is not None
            else None
        )

        if offered is None:
            abort(400)

        if offered.seller_id != current_user.id:
            abort(403)

        if not exchangeable(offered):
            abort(400)

        if offered.id == requested.id:
            abort(400)

        existing = ExchangeRequest.query.filter_by(
            offered_listing_id=offered.id,
            requested_listing_id=requested.id,
            status="pending",
        ).first()

        if existing is not None:
            flash(
                "An exchange request already exists.",
                "error",
            )

            return redirect(
                url_for("exchanges.index")
            )

        exchange = ExchangeRequest(
            offered_listing_id=offered.id,
            requested_listing_id=requested.id,
            proposer_id=current_user.id,
            receiver_id=requested.seller_id,
            status="pending",
        )

        db.session.add(exchange)
        exchange_publisher.notify(
            exchange,
            "created",
            current_user.id,
        )
        db.session.commit()

        flash(
            "Exchange request sent successfully.",
            "success",
        )

        return redirect(
            url_for("exchanges.index")
        )

    return render_template(
        "exchanges/create.html",
        requested=requested,
        offered_listings=offered_listings,
    )


@exchanges_bp.route("/my-exchanges")
@login_required
def index():
    sent = ExchangeRequest.query.filter_by(
        proposer_id=current_user.id
    ).order_by(
        ExchangeRequest.id.desc()
    ).all()

    received = ExchangeRequest.query.filter_by(
        receiver_id=current_user.id
    ).order_by(
        ExchangeRequest.id.desc()
    ).all()

    return render_template(
        "exchanges/index.html",
        sent=sent,
        received=received,
    )


@exchanges_bp.route(
    "/exchanges/<int:exchange_id>/<action>",
    methods=["POST"],
)
@login_required
def update_status(exchange_id, action):
    exchange = db.session.get(
        ExchangeRequest,
        exchange_id,
    )

    if exchange is None:
        abort(404)

    if current_user.id not in (
        exchange.proposer_id,
        exchange.receiver_id,
    ):
        abort(403)

    offered = exchange.offered_listing
    requested = exchange.requested_listing

    if action == "accept":

        if current_user.id != exchange.receiver_id:
            abort(403)

        if exchange.status != "pending":
            abort(400)

        # Reserve both listings atomically.
        # Both must still be active and support exchanges.
        listing_ids = sorted([
            offered.id,
            requested.id,
        ])

        reserve_result = db.session.execute(
            update(Listing)
            .where(
                Listing.id.in_(listing_ids),
                Listing.status == "active",
                Listing.listing_type.in_(EXCHANGE_TYPES),
            )
            .values(status="reserved")
            .execution_options(synchronize_session=False)
        )

        # If either listing could not be reserved,
        # roll back the transaction.
        if reserve_result.rowcount != 2:
            db.session.rollback()
            abort(400)

        # Synchronize the loaded ORM objects.
        exchange.status = "accepted"
        offered.status = "reserved"
        requested.status = "reserved"

        # Reject competing pending requests involving
        # either of the reserved listings.
        competing_requests = ExchangeRequest.query.filter(
            ExchangeRequest.id != exchange.id,
            ExchangeRequest.status == "pending",
            or_(
                ExchangeRequest.offered_listing_id.in_(
                    listing_ids
                ),
                ExchangeRequest.requested_listing_id.in_(
                    listing_ids
                ),
            ),
        ).all()

        for competing in competing_requests:
            competing.status = "rejected"
            exchange_publisher.notify(
                competing,
                "auto_rejected",
                current_user.id,
            )

    elif action == "reject":

        if current_user.id != exchange.receiver_id:
            abort(403)

        if exchange.status != "pending":
            abort(400)

        exchange.status = "rejected"

    elif action == "cancel":

        if exchange.status == "pending":

            if current_user.id != exchange.proposer_id:
                abort(403)

        elif exchange.status == "accepted":

            if (
                offered.status != "reserved"
                or requested.status != "reserved"
            ):
                abort(400)

            offered.status = "active"
            requested.status = "active"

        else:
            abort(400)

        exchange.status = "cancelled"

    elif action == "complete":

        if current_user.id != exchange.receiver_id:
            abort(403)

        if exchange.status != "accepted":
            abort(400)

        if (
            offered.status != "reserved"
            or requested.status != "reserved"
        ):
            abort(400)

        exchange.status = "completed"
        offered.status = "exchanged"
        requested.status = "exchanged"

    else:
        abort(400)

    exchange_publisher.notify(
        exchange,
        exchange.status,
        current_user.id,
    )

    db.session.commit()

    flash(
        f"Exchange request {exchange.status}.",
        "success",
    )

    return redirect(
        url_for("exchanges.index")
    )
