import logging
from django.utils import timezone
from django.http import HttpRequest

logger = logging.getLogger(__name__)

def log_unauthorized_access(request: HttpRequest) -> None:
    timestamp = timezone.now()
    request_path = request.path
    logger.warning(f"Unauthorized access attempt: {request_path} at {timestamp}")