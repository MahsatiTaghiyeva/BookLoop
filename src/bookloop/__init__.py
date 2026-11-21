import os

from flask import Flask, render_template

from src.bookloop.config import Config
from src.bookloop.extensions import db, migrate
from src.book_routes import books_bp


def create_app(config_class=Config):

    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="static",
        instance_relative_config=True
    )

    # Load application configuration
    app.config.from_object(config_class)

    # Ensure the instance directory exists
    os.makedirs(app.instance_path, exist_ok=True)

    # Initialize extensions
    db.init_app(app)
    # Import models so SQLAlchemy and Flask-Migrate can discover them
    from src.bookloop import models
    migrate.init_app(app, db)

    # Register blueprints
    app.register_blueprint(books_bp)

    # Homepage
    @app.route("/")
    def index():
        return render_template("index.html")

    # Dynamic greeting route
    @app.route("/greet/<name>")
    def greet(name):
        return f"Hello, {name}! Welcome to BookLoop."

    return app
