from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import Client, DailyProgress
from .utils import validate_date_range, fetch_daily_progress_data
import logging

logger = logging.getLogger(__name__)

class ClientListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if request.method != 'GET':
            return Response({'detail': 'Method not allowed.'}, status=status.HTTP_405_METHOD_NOT_ALLOWED)

        public_access = request.query_params.get('public_access', 'false').lower() == 'true'
        api_key = request.headers.get('API-Key')
        user_role = request.user.role

        if not public_access and (not api_key or not self.validate_api_key(api_key) and user_role != 'editor'):
            logger.warning(f'Unauthorized access attempt by user: {request.user.username}')
            return Response({'detail': 'Forbidden access.'}, status=status.HTTP_403_FORBIDDEN)

        if not self.is_feature_available():
            return Response({'detail': 'Feature not available.'}, status=status.HTTP_501_NOT_IMPLEMENTED)

        worker_id = request.query_params.get('worker_id')
        start_date = request.query_params.get('start_date')
        end_date = request.query_params.get('end_date')

        if not validate_date_range(start_date, end_date):
            return Response({'detail': 'Invalid date range.'}, status=status.HTTP_400_BAD_REQUEST)

        daily_progress_data = fetch_daily_progress_data(worker_id, start_date, end_date)

        return Response({'detail': 'Success', 'data': daily_progress_data}, status=status.HTTP_200_OK)

    def is_feature_available(self):
        return True

    def validate_api_key(self, api_key):
        # Implement actual API key validation logic here
        return api_key == "valid_api_key"  # Example placeholder logic