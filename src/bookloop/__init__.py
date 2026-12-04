import os

from flask import Flask, render_template

from src.bookloop.config import Config
from src.bookloop.extensions import (
    csrf,
    db,
    login_manager,
    migrate,
)

from src.book_routes import books_bp
from src.bookloop.auth import auth_bp
from src.bookloop.profiles import profiles_bp
from src.bookloop.listings import listings_bp
from src.bookloop.exchanges import exchanges_bp
from src.bookloop.catalogue import catalogue_bp
from src.bookloop.cart import cart_bp


@login_manager.user_loader
def load_user(user_id):
    from src.bookloop.models import User

    try:
        return db.session.get(User, int(user_id))
    except (ValueError, TypeError):
        return None


def create_app(config_class=Config):
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="static",
        instance_relative_config=True,
    )

    app.config.from_object(config_class)

    # A production application must never run without a secret key.
    if (
        app.config.get("APP_ENV") == "production"
        and not app.config.get("SECRET_KEY")
    ):
        raise RuntimeError(
            "SECRET_KEY must be set when APP_ENV is production."
        )

    os.makedirs(app.instance_path, exist_ok=True)

    db.init_app(app)

    from src.bookloop import models

    migrate.init_app(app, db)

    login_manager.login_view = "auth.login"
    login_manager.login_message = "Please log in to access this page."
    login_manager.login_message_category = "info"

    login_manager.init_app(app)
    csrf.init_app(app)

    # Register blueprints
    app.register_blueprint(books_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(profiles_bp)
    app.register_blueprint(listings_bp)
    app.register_blueprint(exchanges_bp)
    app.register_blueprint(catalogue_bp)
    app.register_blueprint(cart_bp)

    from src.bookloop.services.book_covers import (
        get_book_cover,
        get_listing_cover,
    )

    app.jinja_env.globals.update(
        get_book_cover=get_book_cover,
        get_listing_cover=get_listing_cover,
    )

    @app.route("/")
    def index():
        from flask_login import current_user
        from src.bookloop.models import Listing, Favorite

        listings = (
            Listing.query
            .filter_by(status="active")
            .order_by(
                Listing.created_at.desc(),
                Listing.id.desc()
            )
            .limit(14)
            .all()
        )

        favorite_ids = set()

        if current_user.is_authenticated:
            favorites = Favorite.query.filter_by(
                user_id=current_user.id
            ).all()

            favorite_ids = {
                favorite.listing_id
                for favorite in favorites
            }

        return render_template(
            "index.html",
            listings=listings,
            favorite_ids=favorite_ids,
            favorite_count=len(favorite_ids),
        )

    @app.route("/greet/<name>")
    def greet(name):
        return f"Hello, {name}!"

    return app