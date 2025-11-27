from django.http import JsonResponse
from django.views import View
from rest_framework import serializers
from .models import ProjectArea
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.core.exceptions import ObjectDoesNotExist
import logging
import time

logger = logging.getLogger(__name__)

class ProjectAreaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectArea
        fields = ['id', 'name', 'budget_value']

@method_decorator(login_required, name='dispatch')
class ProjectAreaView(View):
    def get(self, request, project_id):
        if not project_id:
            return JsonResponse({'error': 'Project ID is required'}, status=400)
        
        start_time = time.time()
        project_areas = ProjectArea.objects.filter(project_id=project_id)
        serializer = ProjectAreaSerializer(project_areas, many=True)
        response_time = time.time() - start_time
        
        if response_time > 2:
            logger.warning('Response time exceeded 2 seconds for project_id: %s', project_id)
        
        return JsonResponse(serializer.data, safe=False)

    def post(self, request):
        data = request.POST
        project_area_id = data.get('project_area_id')
        budget_value = data.get('budget_value')
        serializer = ProjectAreaSerializer(data=data)

        if not request.user.has_perm('app_name.change_projectarea'):
            self.handle_no_permission()
            return JsonResponse({'error': 'Unauthorized'}, status=403)

        if serializer.is_valid():
            if project_area_id:
                try:
                    project_area = ProjectArea.objects.get(id=project_area_id)
                    serializer = ProjectAreaSerializer(project_area, data=data, partial=True)
                    if serializer.is_valid():
                        serializer.save()
                        if budget_value:
                            project_area.budget_value = budget_value
                            project_area.save()
                        return JsonResponse({'message': 'Project area updated successfully'}, status=200)
                    else:
                        return JsonResponse({'errors': serializer.errors}, status=400)
                except ObjectDoesNotExist:
                    return JsonResponse({'error': 'Project area not found'}, status=404)
            else:
                serializer.save()
                return JsonResponse({'message': 'Project area created successfully'}, status=201)
        else:
            return JsonResponse({'errors': serializer.errors}, status=400)

    def handle_no_permission(self):
        logger.warning('Unauthorized access attempt')
        return JsonResponse({'error': 'Unauthorized'}, status=403)