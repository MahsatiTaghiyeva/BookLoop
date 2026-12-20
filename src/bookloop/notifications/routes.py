from flask import abort, redirect, render_template, url_for
from flask_login import current_user, login_required

from src.bookloop.extensions import db
from src.bookloop.models import Notification
from src.bookloop.notifications import notifications_bp


@notifications_bp.route("/notifications")
@login_required
def index():
    notifications = Notification.query.filter_by(
        user_id=current_user.id
    ).order_by(
        Notification.created_at.desc(),
        Notification.id.desc(),
    ).all()

    return render_template(
        "notifications/index.html",
        notifications=notifications,
    )


@notifications_bp.route(
    "/notifications/<int:notification_id>/open",
    methods=["POST"],
)
@login_required
def open_notification(notification_id):
    notification = Notification.query.filter_by(
        id=notification_id,
        user_id=current_user.id,
    ).first()

    if notification is None:
        abort(404)

    notification.is_read = True
    db.session.commit()

    return redirect(url_for("exchanges.index"))


@notifications_bp.route(
    "/notifications/mark-all-read",
    methods=["POST"],
)
@login_required
def mark_all_read():
    Notification.query.filter_by(
        user_id=current_user.id,
        is_read=False,
    ).update(
        {"is_read": True},
        synchronize_session=False,
    )

    db.session.commit()

    return redirect(url_for("notifications.index"))
