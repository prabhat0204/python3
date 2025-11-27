from flask import request, jsonify
from functools import wraps
import logging

logging.basicConfig(level=logging.INFO)

def log_unauthorized_access(user_id):
    if user_id is not None:
        logging.warning(f"Unauthorized access attempt by user: {user_id}")
    else:
        logging.warning("Unauthorized access attempt by an unknown user.")

def requires_authentication(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        user_id = request.headers.get('X-User-ID')
        if not user_id or not is_authorized(user_id):
            log_unauthorized_access(user_id)
            return jsonify({"message": "Forbidden"}), 403
        return f(*args, **kwargs)
    return decorated_function

def is_authorized(user_id):
    # Implement your actual authorization logic here
    authorized_users = {"user1", "user2", "user3"}  # Example authorized users
    return user_id in authorized_users