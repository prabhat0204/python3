import logging
import sys
from datetime import datetime
from flask import request, jsonify

class Logger:
    def __init__(self):
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.StreamHandler(sys.stdout),
                logging.FileHandler('app.log')
            ]
        )
        self.logger = logging.getLogger()

    def log_unauthorized_access(self, user_info: str, error_details: str):
        log_message = {
            'timestamp': datetime.utcnow().isoformat(),
            'user_info': user_info,
            'error': 'Unauthorized access',
            'details': error_details
        }
        self.logger.warning(log_message)

    def log_error(self, error_message: str, error_details: str):
        log_message = {
            'timestamp': datetime.utcnow().isoformat(),
            'error': error_message,
            'details': error_details
        }
        self.logger.error(log_message)

def structured_error_response(message: str, status_code: int):
    response = {
        'timestamp': datetime.utcnow().isoformat(),
        'error': message,
        'status_code': status_code
    }
    return jsonify(response), status_code

logger = Logger()