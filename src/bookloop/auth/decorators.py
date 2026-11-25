from functools import wraps

from flask import abort
from flask_login import current_user, login_required


def admin_required(view_function):
    """
    Restrict access to authenticated administrators.

    Guests are redirected to the login page.
    Authenticated ordinary users receive HTTP 403 Forbidden.
    Administrators can access the protected route.
    """

    @wraps(view_function)
    @login_required
    def wrapped_view(*args, **kwargs):

        if current_user.role != "admin":
            abort(403)

        return view_function(*args, **kwargs)

    return wrapped_view
