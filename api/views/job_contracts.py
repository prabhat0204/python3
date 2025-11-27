from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import JobContracts
from .serializers import JobContractsExportSerializer
import csv
import io
import logging

logger = logging.getLogger(__name__)

class JobContractsExportView(APIView):
    def get(self, request):
        serializer = JobContractsExportSerializer(data=request.query_params)
        if not serializer.is_valid():
            logger.warning("Invalid query parameters: %s", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        try:
            job_contracts = JobContracts.objects.filter(**serializer.validated_data)
            if not job_contracts.exists():
                return Response({"detail": "No job contracts found."}, status=status.HTTP_404_NOT_FOUND)

            output = io.StringIO()
            writer = csv.writer(output)
            writer.writerow(['ID', 'Title', 'Start Date', 'End Date', 'Employee'])
            for contract in job_contracts:
                writer.writerow([contract.id, contract.title, contract.start_date, contract.end_date, contract.employee])

            output.seek(0)
            response = Response(output.getvalue(), content_type='text/csv')
            response['Content-Disposition'] = 'attachment; filename="job_contracts.csv"'
            return response

        except Exception as e:
            logger.error("Error retrieving job contracts: %s", str(e))
            return Response({"detail": "An error occurred while processing your request."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)