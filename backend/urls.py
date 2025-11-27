from flask import Blueprint
from .views import login_view

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

auth_bp.add_url_rule('/login', view_func=login_view, methods=['POST'])