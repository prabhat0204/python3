import logging
from flask import request, jsonify

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def log_request_details():
    logger.info("Request Details: %s %s", request.method, request.path)
    logger.info("Request Body: %s", request.get_json())

def log_response_status(response):
    logger.info("Response Status: %s", response.status)
    return response

def log_validation_error(error):
    logger.error("Validation Error: %s", error)

def log_exception(exception):
    logger.exception("Exception occurred: %s", exception)