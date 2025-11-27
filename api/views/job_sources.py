from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser
from .serializers import JobSourceSerializer
from .models import JobSource

class JobSourcesViewSet(viewsets.ViewSet):
    permission_classes = [IsAdminUser]

    def create(self, request):
        serializer = JobSourceSerializer(data=request.data)
        if serializer.is_valid():
            job_source = serializer.save()
            return Response({"message": "Job source created successfully.", "id": job_source.id}, status=status.HTTP_201_CREATED)
        return Response({"error": "Invalid data."}, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, pk=None):
        try:
            job_source = JobSource.objects.get(pk=pk)
            job_source.delete()
            return Response({"message": "Job source deleted successfully."}, status=status.HTTP_200_OK)
        except JobSource.DoesNotExist:
            return Response({"error": "Job source not found."}, status=status.HTTP_404_NOT_FOUND)
        except Exception:
            return Response({"error": "An error occurred."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)