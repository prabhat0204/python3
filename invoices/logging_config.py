import logging
import os

LOG_DIR = os.path.join(os.path.dirname(__file__), 'logs')
os.makedirs(LOG_DIR, exist_ok=True)

LOG_FILE = os.path.join(LOG_DIR, 'app.log')

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)

def log_unauthorized_access(user_id: str):
    logging.warning(f'Unauthorized access attempt by user: {user_id}')

def log_error(error_message: str):
    logging.error(f'Error occurred: {error_message}')