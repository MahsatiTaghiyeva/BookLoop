from flask import Flask, render_template

from src.bookloop.config import Config
from src.book_routes import books_bp


def create_app():

    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="static"
    )

    # Load configuration
    app.config.from_object(Config)

    # Register Blueprints
    app.register_blueprint(books_bp)

    # Homepage
    @app.route("/")
    def index():
        return render_template("index.html")

    # Dynamic route
    @app.route("/greet/<name>")
    def greet(name):
        return f"Hello, {name}! Welcome to BookLoop."

    return app