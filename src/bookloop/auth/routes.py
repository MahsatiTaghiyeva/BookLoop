from sqlalchemy.exc import IntegrityError
from flask import (
    flash,
    redirect,
    render_template,
    url_for,
)

from src.bookloop.extensions import db
from src.bookloop.models.user import User
from src.bookloop.auth import auth_bp
from src.bookloop.auth.forms import RegistrationForm


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    form = RegistrationForm()

    if form.validate_on_submit():
        user = User(
            name=form.name.data.strip(),
            email=form.email.data.strip().lower(),
        )

        user.set_password(form.password.data)

        try:
            db.session.add(user)
            db.session.commit()

            flash(
                "Your account has been created successfully!",
                "success",
            )

            return redirect(url_for("auth.register"))

        except IntegrityError:
            db.session.rollback()

            flash(
                "An account with this email address already exists.",
                "danger",
            )

    return render_template(
        "auth/register.html",
        form=form,
    )
