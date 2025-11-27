from flask import request, jsonify
import logging
from functools import wraps
from datetime import datetime
from typing import Callable, Any

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

def log_unauthorized_access(f: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(f)
    def decorated_function(*args: Any, **kwargs: Any) -> Any:
        user_id = request.headers.get('User-ID', 'Unknown User')
        request_path = request.path
        timestamp = datetime.utcnow().isoformat()

        if not request.authorization:  # Check for authorization header
            logging.warning(f'Unauthorized access attempt: User ID: {user_id}, Path: {request_path}, Timestamp: {timestamp}')
            return jsonify({'error': 'Unauthorized access'}), 401

        return f(*args, **kwargs)

    return decorated_function