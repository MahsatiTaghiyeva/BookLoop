from flask_login import LoginManager
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect


db = SQLAlchemy()
migrate = Migrate()

# Authentication and session management
login_manager = LoginManager()

# Protection against Cross-Site Request Forgery
csrf = CSRFProtect()
