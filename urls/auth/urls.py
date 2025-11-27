from flask import Blueprint
from .views import RegisterView

auth_bp = Blueprint('auth', __name__)

auth_bp.add_url_rule('/auth/register/', view_func=RegisterView.as_view('register'), methods=['GET', 'POST'])