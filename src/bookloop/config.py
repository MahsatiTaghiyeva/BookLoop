class Config:

    SECRET_KEY = "dev-secret-key"

    # Database configuration will be added in PW4
    SQLALCHEMY_DATABASE_URI = "sqlite:///bookloop.db"

    SQLALCHEMY_TRACK_MODIFICATIONS = False