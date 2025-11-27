from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .serializers import PsrSerializer
from .models import Project
from django.core.mail import send_mail
from django.utils import timezone

class SendPsrView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = PsrSerializer(data=request.data)
        if serializer.is_valid():
            project_id = serializer.validated_data['project_id']
            start_date = serializer.validated_data['start_date']
            end_date = serializer.validated_data['end_date']

            try:
                project = Project.objects.get(id=project_id)
                psr_content = self.generate_psr(project, start_date, end_date)
                self.send_email(project, psr_content)
                return Response({"message": "Project Status Report sent successfully."}, status=status.HTTP_200_OK)
            except Project.DoesNotExist:
                return Response({"error": "Project not found."}, status=status.HTTP_404_NOT_FOUND)
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def generate_psr(self, project, start_date, end_date):
        # Logic to generate PSR content based on project and date range
        return f"PSR for {project.name} from {start_date} to {end_date}"

    def send_email(self, project, psr_content):
        send_mail(
            subject=f"Project Status Report for {project.name}",
            message=psr_content,
            from_email='from@example.com',
            recipient_list=[project.manager_email],
            fail_silently=False,
        )