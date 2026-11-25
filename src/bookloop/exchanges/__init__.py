from flask import Blueprint

exchanges_bp = Blueprint("exchanges", __name__)

from src.bookloop.exchanges import routes