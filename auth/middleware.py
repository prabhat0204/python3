from flask import request, jsonify
import logging
from datetime import datetime

logging.basicConfig(filename='activation_attempts.log', level=logging.INFO)

def log_activation_attempt(success: bool, activation_code: str):
    timestamp = datetime.utcnow().isoformat()
    logging.info(f"{timestamp} - Activation Code: {activation_code} - Success: {success}")

def activation_logging_middleware(app):
    @app.before_request
    def before_request():
        if request.path == '/activate' and request.method == 'POST':
            activation_code = request.json.get('activation_code')
            if activation_code:
                # Here you would typically check if the activation code is valid
                # For demonstration, we assume it fails if it's not 'valid_code'
                success = activation_code == 'valid_code'
                log_activation_attempt(success, activation_code)

    return app