from django.http import JsonResponse
from django.views import View
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ObjectDoesNotExist
from django.db import transaction
from .models import Project
from .serializers import ProjectSerializer
import logging
from typing import Any, Dict

logger = logging.getLogger(__name__)

@method_decorator(login_required, name='dispatch')
class ProjectBudgetView(View):

    def get(self, request, project_id: int) -> JsonResponse:
        try:
            project = Project.objects.get(id=project_id)
            serializer = ProjectSerializer(project)
            return JsonResponse(serializer.data, status=200)
        except ObjectDoesNotExist:
            logger.warning(f"Unauthorized access attempt for project_id: {project_id} by user: {request.user}")
            return JsonResponse({'error': 'Project not found.'}, status=404)
        except Exception as e:
            logger.error(f"Error retrieving project: {str(e)}")
            return JsonResponse({'error': 'An error occurred.'}, status=500)

    def post(self, request, project_id: int) -> JsonResponse:
        budget_notes = request.POST.get('budget_notes')
        budget_value = request.POST.get('budget_value')

        try:
            budget_value_float = float(budget_value)
            if budget_value_float < 0:
                return JsonResponse({'error': 'Budget value must be a non-negative number.'}, status=400)
        except (ValueError, TypeError):
            return JsonResponse({'error': 'Budget value must be a non-negative number.'}, status=400)

        try:
            with transaction.atomic():
                project = Project.objects.get(id=project_id)
                project.budget_value = budget_value_float
                project.budget_notes = budget_notes

                if project.budget_value == 0:
                    project.budget_notes = ''
                
                project.save()
                logger.info(f"Budget updated for project {project_id}. New budget value: {project.budget_value}")

            return JsonResponse({'message': 'Budget updated successfully.'}, status=200)
        except ObjectDoesNotExist:
            logger.warning(f"Unauthorized access attempt for project_id: {project_id} by user: {request.user}")
            return JsonResponse({'error': 'Project not found.'}, status=404)
        except Exception as e:
            logger.error(f"Error updating budget: {str(e)}")
            return JsonResponse({'error': 'An error occurred.'}, status=500)