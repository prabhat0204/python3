from rest_framework import generics, viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .serializers.schedule_serializers import ScheduleSerializer
from .serializers.task_serializers import TaskSerializer
from .serializers.supplier_serializers import SupplierSerializer
from .serializers.note_serializers import NoteSerializer
from .serializers.project_serializers import ProjectSerializer
from .serializers.budget_serializers import BudgetSerializer
from .models.schedule import Schedule
from .models.task import Task
from .models.supplier import Supplier
from .models.note import Note
from .models.project import Project
from .models.budget import Budget
from rest_framework import serializers
import logging

logger = logging.getLogger(__name__)

class ScheduleView(generics.CreateAPIView):
    serializer_class = ScheduleSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        schedule_data = serializer.validated_data
        if Schedule.objects.filter(start_time__lt=schedule_data['end_time'], end_time__gt=schedule_data['start_time']).exists():
            raise serializers.ValidationError("Schedule conflict detected.")
        serializer.save()
        logger.info("Schedule created successfully.")

class RetrieveTasksView(generics.ListAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        project_id = self.request.query_params.get('project_id')
        task_status = self.request.query_params.get('task_status')
        queryset = Task.objects.all()
        if project_id:
            queryset = queryset.filter(project_id=project_id)
        if task_status:
            queryset = queryset.filter(status=task_status)
        return queryset

class AddTaskView(generics.CreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save()
        logger.info("Task added successfully.")

class TaskScheduleView(generics.UpdateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    queryset = Task.objects.all()

    def perform_update(self, serializer):
        task = self.get_object()
        task.estimated_hours = serializer.validated_data.get('estimated_hours', task.estimated_hours)
        task.save()
        logger.info("Task scheduled successfully.")

class SupplierViewSet(viewsets.ModelViewSet):
    serializer_class = SupplierSerializer
    permission_classes = [IsAuthenticated]
    queryset = Supplier.objects.all()

class NoteViewSet(viewsets.ModelViewSet):
    serializer_class = NoteSerializer
    permission_classes = [IsAuthenticated]
    queryset = Note.objects.all()

class ClientProjectInfoView(generics.RetrieveAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        client_id = self.kwargs['client_id']
        return Project.objects.filter(client_id=client_id)

class BudgetManagementView(generics.ListAPIView):
    serializer_class = BudgetSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        project_id = self.request.query_params.get('project_id')
        return Budget.objects.filter(project_id=project_id)

class SyncWorkspacesView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        # Synchronization logic here
        return Response({"message": "Workspaces synchronized."}, status=status.HTTP_200_OK)

class DigestView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        # Trigger digest process logic here
        return Response({"message": "Digest process triggered."}, status=status.HTTP_200_OK)