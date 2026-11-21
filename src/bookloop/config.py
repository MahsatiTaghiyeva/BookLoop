import os


class Config:
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "development-secret-key-change-before-production"
    )

    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        "sqlite:///bookloop.db"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
