import pandas as pd
from django.http import HttpResponse
from django.views import View
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import SupplierEvaluation
import logging

logger = logging.getLogger(__name__)

class SupplierEvaluationsExportView(View):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        if not self.has_access(user):
            return Response({"error": "Unauthorized"}, status=status.HTTP_403_FORBIDDEN)

        query_params = self.validate_query_params(request.GET)
        if not query_params:
            return Response({"error": "Invalid parameters"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            evaluations = self.get_supplier_evaluations(query_params)
            if evaluations.count() == 0:
                return Response({"error": "No evaluations found"}, status=status.HTTP_404_NOT_FOUND)

            response = self.create_csv_response(evaluations)
            return response

        except Exception as e:
            logger.error(f"Error retrieving supplier evaluations: {e}")
            return Response({"error": "Internal server error"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def has_access(self, user):
        return user.is_authenticated and user.role in ['admin', 'manager']

    def validate_query_params(self, params):
        valid_params = {}
        if 'supplier_id' in params:
            valid_params['supplier_id'] = params['supplier_id']
        if 'date_range' in params:
            valid_params['date__range'] = params['date_range'].split(',')
        return valid_params if valid_params else None

    def get_supplier_evaluations(self, query_params):
        return SupplierEvaluation.objects.filter(**query_params)

    def create_csv_response(self, evaluations):
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="supplier_evaluations.csv"'
        
        evaluations_df = pd.DataFrame(list(evaluations.values()))
        evaluations_df.to_csv(response, index=False)
        
        return response