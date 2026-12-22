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
from src.bookloop.notifications import notifications_bp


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

    @app.context_processor
    def inject_favorite_count():
        from flask_login import current_user
        if not current_user.is_authenticated:
            return {"favorite_count": 0}
        from src.bookloop.models import Favorite
        return {"favorite_count": Favorite.query.filter_by(user_id=current_user.id).count()}

    @app.context_processor
    def inject_notification_count():
        from flask_login import current_user
        if not current_user.is_authenticated:
            return {"notification_count": 0}
        from src.bookloop.models import Notification
        return {
            "notification_count": Notification.query.filter_by(
                user_id=current_user.id,
                is_read=False,
            ).count()
        }

    # Register blueprints
    app.register_blueprint(books_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(profiles_bp)
    app.register_blueprint(listings_bp)
    app.register_blueprint(exchanges_bp)
    app.register_blueprint(catalogue_bp)
    app.register_blueprint(cart_bp)
    app.register_blueprint(notifications_bp)

    from src.bookloop.services.book_covers import (
        get_book_cover,
        get_listing_cover,
    )
    from src.bookloop.listings.image_service import get_listing_image_url

    app.jinja_env.globals.update(
        get_book_cover=get_book_cover,
        get_listing_cover=get_listing_cover,
        get_listing_image_url=get_listing_image_url,
    )

    @app.route("/")
    def index():
        from flask_login import current_user
        from sqlalchemy import func
        from sqlalchemy.orm import joinedload
        from src.bookloop.models import Book, Category, Favorite, Listing
        from src.bookloop.services.reader_categories import READER_CATEGORIES

        listings = (
            Listing.query.options(joinedload(Listing.book))
            .filter_by(status="active")
            .order_by(
                Listing.created_at.desc(),
                Listing.id.desc()
            )
            .limit(14)
            .all()
        )
        saves = (
            db.session.query(Favorite.listing_id, func.count().label("total"))
            .group_by(Favorite.listing_id)
            .subquery()
        )
        featured = (
            Listing.query.options(joinedload(Listing.book))
            .join(saves, saves.c.listing_id == Listing.id)
            .filter(Listing.status == "active")
            .order_by(saves.c.total.desc(), Listing.created_at.desc(), Listing.id.desc())
            .limit(7)
            .all()
        )
        category_counts = (
            db.session.query(Category, func.count(Listing.id))
            .outerjoin(Book, Book.category_id == Category.id)
            .outerjoin(Listing, (Listing.book_id == Book.id) & (Listing.status == "active"))
            .filter(Category.name.in_([name for name, _ in READER_CATEGORIES]))
            .group_by(Category.id)
            .all()
        )
        by_name = {category.name: (category, count) for category, count in category_counts}
        categories = [
            (*by_name[name], icon) for name, icon in READER_CATEGORIES if name in by_name
        ]

        featured_isbns = (
            "9780156012195",  # The Little Prince
            "9780547928227",  # The Hobbit
            "9780141439518",  # Pride and Prejudice
            "9780743273565",  # The Great Gatsby
            "9780451524935",  # 1984
        )
        suggested = Book.query.options(joinedload(Book.category))
        by_isbn = {
            book.isbn: book for book in suggested.filter(Book.isbn.in_(featured_isbns))
        }
        carousel_books = [by_isbn[isbn] for isbn in featured_isbns if isbn in by_isbn]
        remaining = len(featured_isbns) - len(carousel_books)
        if remaining:
            carousel_books.extend(
                suggested.filter(Book.id.not_in([book.id for book in carousel_books]))
                .order_by(Book.id.desc())
                .limit(remaining)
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

        raise render_template(
            "BookLoop demo failure",
            listings=listings,
            featured=featured,
            carousel_books=carousel_books,
            categories=categories,
            favorite_ids=favorite_ids,
            favorite_count=len(favorite_ids),
        )

    @app.route("/greet/<name>")
    def greet(name):
        return f"Hello, {name}!"

    @app.errorhandler(404)
    def page_not_found(error):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def internal_server_error(error):
        return render_template("errors/500.html"), 500

    return app
