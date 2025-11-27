import logging
from flask import request

# Configure logging settings
logging.basicConfig(
    filename='unauthorized_access.log',
    level=logging.WARNING,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def log_unauthorized_access():
    ip_address = request.remote_addr
    logging.warning(f'Unauthorized access attempt from IP: {ip_address}')

def log_error(error_message: str):
    logging.error(f'Error occurred: {error_message}')