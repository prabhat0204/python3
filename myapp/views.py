from django.http import HttpRequest, HttpResponse
from django.shortcuts import render
import logging
from django.utils import timezone

logger = logging.getLogger(__name__)

def error_403_view(request: HttpRequest) -> HttpResponse:
    heading = "Forbidden"
    message = "You do not have permission to access this resource."
    
    # Log unauthorized access attempt
    ip_address = request.META.get('REMOTE_ADDR')
    requested_url = request.build_absolute_uri()
    timestamp = timezone.now()
    
    logger.warning(f"Unauthorized access attempt: {timestamp} - IP: {ip_address} - URL: {requested_url}")
    
    context = {
        'heading': heading,
        'message': message,
    }
    
    return render(request, '403.html', context)