from flask import Blueprint

catalogue_bp = Blueprint("catalogue", __name__)

from src.bookloop.catalogue import routes