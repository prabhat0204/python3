from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from rest_framework.pagination import PageNumberPagination
from django.utils import timezone
from .models import JobRate
from .utils import generate_csv
import logging

logger = logging.getLogger(__name__)

class JobRatesExportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        if not user.has_perm('app_name.view_jobrate'):
            logger.warning(f'Unauthorized access attempt by user: {user.username}')
            return Response({'error': 'Unauthorized access'}, status=status.HTTP_403_FORBIDDEN)

        job_type = request.query_params.get('job_type', None)
        status_filter = request.query_params.get('status', None)
        start_date = request.query_params.get('start_date', None)
        end_date = request.query_params.get('end_date', None)
        page = request.query_params.get('page', 1)

        if not self.validate_parameters(job_type, status_filter, start_date, end_date):
            return Response({'error': 'Invalid parameters'}, status=status.HTTP_400_BAD_REQUEST)

        filters = {}
        if job_type:
            filters['job_type'] = job_type
        if status_filter:
            filters['status'] = status_filter
        if start_date:
            filters['date__gte'] = timezone.datetime.fromisoformat(start_date)
        if end_date:
            filters['date__lte'] = timezone.datetime.fromisoformat(end_date)

        try:
            job_rates = JobRate.objects.filter(**filters)
            paginator = PageNumberPagination()
            paginated_job_rates = paginator.paginate_queryset(job_rates, request)
            csv_file = generate_csv(paginated_job_rates)

            response = Response(csv_file, content_type='text/csv')
            response['Content-Disposition'] = 'attachment; filename="job_rates.csv"'
            logger.info(f'Successfully exported job rates for user: {user.username}')
            return response

        except Exception as e:
            logger.error(f'Error retrieving job rates: {str(e)}')
            return Response({'error': 'Internal server error'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def validate_parameters(self, job_type, status_filter, start_date, end_date):
        if start_date and not self.is_valid_date(start_date):
            return False
        if end_date and not self.is_valid_date(end_date):
            return False
        return True

    def is_valid_date(self, date_str):
        try:
            timezone.datetime.fromisoformat(date_str)
            return True
        except ValueError:
            return False