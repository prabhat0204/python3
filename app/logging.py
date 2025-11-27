import logging
from django.utils.log import AdminEmailHandler

logger = logging.getLogger('django.security')
logger.setLevel(logging.INFO)

# Create a file handler for logging unauthorized access attempts
file_handler = logging.FileHandler('unauthorized_access.log')
file_handler.setLevel(logging.WARNING)

# Create an email handler for critical errors
email_handler = AdminEmailHandler()
email_handler.setLevel(logging.ERROR)

# Create a formatter and set it for both handlers
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
file_handler.setFormatter(formatter)
email_handler.setFormatter(formatter)

# Add the handlers to the logger
logger.addHandler(file_handler)
logger.addHandler(email_handler)

def log_unauthorized_access(user_ip: str, attempted_url: str) -> None:
    logger.warning(f'Unauthorized access attempt from IP: {user_ip} to URL: {attempted_url}')

def log_error(error_message: str) -> None:
    logger.error(f'Error occurred: {error_message}')