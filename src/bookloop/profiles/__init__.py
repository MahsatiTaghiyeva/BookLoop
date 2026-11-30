from flask import Blueprint

profiles_bp = Blueprint(
    "profiles",
    __name__,
    url_prefix="/profile",
)

from src.bookloop.profiles import routes  # noqa: E402, F401

