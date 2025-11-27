import logging
from django.utils.timezone import now
from django.http import JsonResponse
from django.utils.deprecation import MiddlewareMixin
from django.contrib.auth.decorators import login_required

logger = logging.getLogger(__name__)

class RequestLoggingMiddleware(MiddlewareMixin):
    def process_request(self, request):
        user_info = request.user.username if request.user.is_authenticated else 'Anonymous'
        logger.info(f"Request: {request.method} {request.get_full_path()} from {user_info} at {now()}")
    
    def process_response(self, request, response):
        logger.info(f"Response: {response.status_code} for {request.method} {request.get_full_path()}")
        return response

class AuthenticationMiddleware(MiddlewareMixin):
    def process_view(self, request, view_func, view_args, view_kwargs):
        if not request.user.is_authenticated:
            logger.warning(f"Unauthorized access attempt by {request.META.get('REMOTE_ADDR')} at {now()}")
            return JsonResponse({'error': 'Unauthorized'}, status=401)

class ExceptionHandlingMiddleware(MiddlewareMixin):
    def process_exception(self, request, exception):
        logger.error(f"Unhandled exception: {exception} at {now()}")
        return JsonResponse({'error': 'An error occurred. Please try again later.'}, status=500)

# In your Django settings, add the middleware classes to MIDDLEWARE
# MIDDLEWARE = [
#     ...
#     'app.middleware.RequestLoggingMiddleware',
#     'app.middleware.AuthenticationMiddleware',
#     'app.middleware.ExceptionHandlingMiddleware',
#     ...
# ]