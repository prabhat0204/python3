from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User
from .models import Project, Budget
from .constants import USER_ROLE_STAFF
import logging

logger = logging.getLogger(__name__)

class BudgetStatisticsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        
        if not user.is_authenticated:
            logger.warning("Unauthorized access attempt.")
            return Response({"detail": "Unauthorized"}, status=status.HTTP_401_UNAUTHORIZED)

        if user.role != USER_ROLE_STAFF:
            logger.warning("Forbidden access attempt by user: %s", user.username)
            return Response({"detail": "Forbidden"}, status=status.HTTP_403_FORBIDDEN)

        user_id = request.query_params.get('user_id')
        date_range = request.query_params.get('date_range')

        if not user_id or not date_range:
            return Response({"detail": "user_id and date_range are required."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            projects = Project.objects.filter(user_id=user_id)
            if not projects.exists():
                return Response({"detail": "No projects found."}, status=status.HTTP_404_NOT_FOUND)

            budget_statistics = []
            for project in projects:
                budget_data = Budget.objects.filter(project=project, date__range=date_range)
                if not budget_data.exists():
                    return Response({"detail": "No budget data found."}, status=status.HTTP_404_NOT_FOUND)

                for budget in budget_data:
                    budget_statistics.append({
                        "project_id": project.id,
                        "budget_amount": budget.amount,
                        "time_period": budget.date
                    })

            logger.info("Budget statistics retrieved successfully for user: %s", user.username)
            return Response(budget_statistics, status=status.HTTP_200_OK)

        except Exception as e:
            logger.error("Error retrieving budget statistics: %s", str(e))
            return Response({"detail": "An error occurred."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)