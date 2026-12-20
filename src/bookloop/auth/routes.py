from urllib.parse import urlsplit

from flask import flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user

from src.bookloop.auth import auth_bp
from src.bookloop.auth.forms import RegistrationForm, LoginForm
from src.bookloop.services.auth_service import (
    AuthService,
    EmailAlreadyRegisteredError,
    InvalidCredentialsError,
)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("index"))

    form = RegistrationForm()

    if form.validate_on_submit():
        auth_service = AuthService()

        try:
            auth_service.register_user(
                name=form.name.data,
                email=form.email.data,
                password=form.password.data,
            )

            flash("Your account has been created successfully!", "success")
            return redirect(url_for("auth.login"))

        except EmailAlreadyRegisteredError as error:
            flash(str(error), "danger")

    return render_template("auth/register.html", form=form)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("index"))

    form = LoginForm()
    login_error = None

    if form.validate_on_submit():
        auth_service = AuthService()

        try:
            user = auth_service.authenticate_user(
                email=form.email.data,
                password=form.password.data,
            )

            login_user(user)

            flash(f"Welcome back, {user.name}!", "success")

            next_page = request.args.get("next")

            if _is_safe_redirect_url(next_page):
                return redirect(next_page)

            if user.role == "admin":
                return redirect(url_for("catalogue.index"))

            return redirect(url_for("index"))

        except InvalidCredentialsError as error:
            login_error = str(error)

    return render_template("auth/login.html", form=form, login_error=login_error)


@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()

    flash("You have been logged out successfully.", "success")

    return redirect(url_for("index"))


def _is_safe_redirect_url(target):
    if not target:
        return False

    parsed_url = urlsplit(target)

    return (
        target.startswith("/")
        and not target.startswith("//")
        and "\\" not in target
        and not parsed_url.scheme
        and not parsed_url.netloc
    )
