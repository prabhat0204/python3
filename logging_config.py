import logging
import os
from datetime import datetime

LOG_FILE_PATH = os.path.join(os.path.dirname(__file__), 'app.log')

logging.basicConfig(
    filename=LOG_FILE_PATH,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def sanitize_input(user_input: str) -> str:
    return user_input.replace('\n', '').replace('\r', '').replace(';', '')

def log_unauthorized_access(user_id: str, resource: str) -> None:
    sanitized_user_id = sanitize_input(user_id)
    sanitized_resource = sanitize_input(resource)
    logging.warning(f'Unauthorized access attempt by User ID: {sanitized_user_id} on Resource: {sanitized_resource}')