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
from src.bookloop.listings import listings_bp


@login_manager.user_loader
def load_user(user_id):
    """Load a user from the database using their ID."""

    from src.bookloop.models.user import User

    try:
        user_id = int(user_id)
    except (TypeError, ValueError):
        return None

    return db.session.get(User, user_id)


def create_app(config_class=Config):
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="static",
        instance_relative_config=True,
    )

    app.config.from_object(config_class)

    os.makedirs(app.instance_path, exist_ok=True)

    # Initialize database
    db.init_app(app)

    # Import models so SQLAlchemy and Flask-Migrate can discover them
    from src.bookloop import models

    # Initialize database migrations
    migrate.init_app(app, db)

    # Initialize authentication
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Please log in to access this page."
    login_manager.login_message_category = "info"
    login_manager.init_app(app)

    # Initialize CSRF protection
    csrf.init_app(app)

    # Register existing book routes
    app.register_blueprint(books_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(listings_bp)

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/greet/<name>")
    def greet(name):
        return f"Hello, {name}! Welcome to BookLoop."

    return app
