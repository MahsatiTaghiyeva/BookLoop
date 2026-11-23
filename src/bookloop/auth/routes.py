from flask import flash, redirect, render_template, url_for

from src.bookloop.auth import auth_bp
from src.bookloop.auth.forms import RegistrationForm
from src.bookloop.services.auth_service import (
    AuthService,
    EmailAlreadyRegisteredError,
)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    form = RegistrationForm()

    if form.validate_on_submit():
        auth_service = AuthService()

        try:
            auth_service.register_user(
                name=form.name.data,
                email=form.email.data,
                password=form.password.data,
            )

            flash(
                "Your account has been created successfully!",
                "success",
            )

            return redirect(url_for("auth.register"))

        except EmailAlreadyRegisteredError as error:
            flash(str(error), "danger")

    return render_template(
        "auth/register.html",
        form=form,
    )
