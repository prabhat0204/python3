from django.http import JsonResponse, HttpResponse
from django.contrib.auth.decorators import login_required, user_passes_test
from django.utils.decorators import method_decorator
from django.views import View
from django.core.exceptions import ValidationError
from .models import TimeEntry
from .csv_generator import generate_csv
import logging
import re

logger = logging.getLogger(__name__)

def is_admin(user):
    return user.has_perm('app_name.ROLE_ADMIN')

@method_decorator(login_required, name='dispatch')
@method_decorator(user_passes_test(is_admin), name='dispatch')
class TimeEntryExportView(View):
    def get(self, request):
        date_range = request.GET.get('dateRange')
        status = request.GET.get('status')
        user_id = request.GET.get('userId')

        if not self.validate_date_range(date_range):
            return JsonResponse({'error': 'Invalid date range format.'}, status=400)

        if not self.validate_status(status):
            return JsonResponse({'error': 'Invalid status.'}, status=400)

        if not self.validate_user_id(user_id):
            return JsonResponse({'error': 'Invalid user ID.'}, status=400)

        try:
            time_entries = TimeEntry.objects.filter(
                date__range=date_range,
                status=status,
                user_id=user_id
            )
        except Exception as e:
            logger.error(f"Database error: {e}")
            return JsonResponse({'error': 'Internal Server Error.'}, status=500)

        if not time_entries.exists():
            return JsonResponse({'error': 'No time entries found.'}, status=404)

        csv_file = generate_csv(time_entries)
        response = HttpResponse(csv_file, content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="time_entries.csv"'
        return response

    def validate_date_range(self, date_range):
        if not date_range:
            return False
        pattern = r'^\d{4}-\d{2}-\d{2} \d{4}-\d{2}-\d{2}$'
        return re.match(pattern, date_range) is not None

    def validate_status(self, status):
        valid_statuses = ['approved', 'pending', 'rejected']
        return status in valid_statuses

    def validate_user_id(self, user_id):
        return user_id.isdigit() and int(user_id) > 0