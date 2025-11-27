from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
import logging
from .models import Project
from .serializers import ProjectSerializer

logger = logging.getLogger(__name__)

class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        logger.info("Incoming request body: %s", request.data)
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            if Project.objects.filter(name=serializer.validated_data['name']).exists():
                logger.warning("Project with the same name already exists.")
                return Response({"detail": "Project with this name already exists."}, status=status.HTTP_409_CONFLICT)
            project = serializer.save()
            logger.info("Project created successfully: %s", project)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        logger.error("Validation errors: %s", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)