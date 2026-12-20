import os


class Config:
    APP_ENV = os.environ.get("APP_ENV", "development").lower()

    # Production must receive its secret key through the environment.
    # Development keeps a fallback so the project is easy to run locally.
    SECRET_KEY = os.environ.get("SECRET_KEY") or (
        None
        if APP_ENV == "production"
        else "development-secret-key-change-before-production"
    )

    DATABASE_URL = os.environ.get(
        "DATABASE_URL",
        "sqlite:///bookloop.db"
    )

    if DATABASE_URL.startswith("postgres://"):
        DATABASE_URL = DATABASE_URL.replace(
            "postgres://",
            "postgresql+psycopg://",
            1
        )
    elif DATABASE_URL.startswith("postgresql://"):
        DATABASE_URL = DATABASE_URL.replace(
            "postgresql://",
            "postgresql+psycopg://",
            1
        )

    SQLALCHEMY_DATABASE_URI = DATABASE_URL

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Cloudinary image storage.
    CLOUDINARY_CLOUD_NAME = os.environ.get("CLOUDINARY_CLOUD_NAME")
    CLOUDINARY_API_KEY = os.environ.get("CLOUDINARY_API_KEY")
    CLOUDINARY_API_SECRET = os.environ.get("CLOUDINARY_API_SECRET")

    # Limit the complete incoming request (including multipart overhead).
    # Individual listing images are separately limited to 5 MB.
    MAX_CONTENT_LENGTH = 6 * 1024 * 1024

    # Session cookie security
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

    SESSION_COOKIE_SECURE = os.environ.get(
        "SESSION_COOKIE_SECURE",
        "true" if APP_ENV == "production" else "false"
    ).lower() in ("true", "1", "yes", "on")

    # Debug mode is disabled unless explicitly enabled.
    DEBUG = os.environ.get("FLASK_DEBUG", "false").lower() in (
        "true",
        "1",
        "yes",
        "on"
    )
