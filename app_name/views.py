from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import PasswordResetSerializer, JobDataSerializer
from .models import Job
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from datetime import timedelta

class PasswordResetView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = PasswordResetSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({"message": "Password has been reset successfully."}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class JobDataView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        budget = request.query_params.get('budget', None)
        over_budget = request.query_params.get('over_budget', False)
        sort_by = request.query_params.get('sort_by', 'created_at')

        thirty_days_ago = timezone.now() - timedelta(days=30)
        jobs = Job.objects.filter(created_at__gte=thirty_days_ago)

        if budget:
            if over_budget:
                jobs = jobs.filter(budget__gt=budget)
            else:
                jobs = jobs.filter(budget__lte=budget)

        if sort_by:
            jobs = jobs.order_by(sort_by)

        if not jobs.exists():
            return Response({"message": "No jobs found."}, status=status.HTTP_404_NOT_FOUND)

        serializer = JobDataSerializer(jobs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)