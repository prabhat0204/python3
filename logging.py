import logging
from django.utils import timezone

# General Logging Setup
logger = logging.getLogger('my_app_logger')
logger.setLevel(logging.INFO)
handler = logging.FileHandler('app.log')
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)

def log_unauthorized_access(user_id: str, ip_address: str, attempted_api_key: str) -> None:
    logger.warning(f'Unauthorized access attempt: User ID: {user_id}, IP: {ip_address}, API Key: {attempted_api_key}')

def log_access_attempt(user_id: str, success: bool, error_message: str = '') -> None:
    if success:
        logger.info(f'Successful access attempt: User ID: {user_id}')
    else:
        logger.error(f'Failed access attempt: User ID: {user_id}, Error: {error_message}')

def log_update_operation(user_id: str, task_id: str) -> None:
    logger.info(f'Update operation: User ID: {user_id}, Task ID: {task_id}')

def log_deletion_attempt(user_id: str, success: bool, schedule_id: str = '') -> None:
    if success:
        logger.info(f'Successful deletion: User ID: {user_id}, Schedule ID: {schedule_id}')
    else:
        logger.warning(f'Failed deletion attempt: User ID: {user_id}')

def log_password_reset_request(email: str) -> None:
    logger.info(f'Password reset request: Email: {email}, Timestamp: {timezone.now()}')

def log_data_retrieval_error(error_message: str) -> None:
    logger.error(f'Data retrieval error: {error_message}')

def log_synchronization_process(success: bool, details: str) -> None:
    if success:
        logger.info(f'Synchronization successful: {details}')
    else:
        logger.error(f'Synchronization failed: {details}')