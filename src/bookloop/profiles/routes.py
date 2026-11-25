from flask import (
    flash,
    redirect,
    render_template,
    url_for,
)
from flask_login import current_user, login_required

from src.bookloop.profiles import profiles_bp
from src.bookloop.profiles.forms import ProfileForm
from src.bookloop.services.profile_service import ProfileService


@profiles_bp.route("/")
@login_required
def view_profile():
    """Display the currently logged-in user's profile."""

    profile_service = ProfileService()
    user = profile_service.get_profile(current_user.id)

    if user is None:
        flash("Profile not found.", "danger")
        return redirect(url_for("index"))

    return render_template(
        "profiles/view.html",
        user=user,
    )


@profiles_bp.route("/edit", methods=["GET", "POST"])
@login_required
def edit_profile():
    """Allow the currently logged-in user to edit their profile."""

    profile_service = ProfileService()
    form = ProfileForm(obj=current_user)

    if form.validate_on_submit():
        try:
            profile_service.update_profile(
                user_id=current_user.id,
                name=form.name.data,
                bio=form.bio.data,
                city=form.city.data,
                profile_image=form.profile_image.data,
            )

            flash("Your profile has been updated successfully!", "success")
            return redirect(url_for("profiles.view_profile"))

        except ValueError as error:
            flash(str(error), "danger")

    return render_template(
        "profiles/edit.html",
        form=form,
    )