from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.views import APIView
from rest_framework import status
from .serializers import ForgotPasswordSerializer
from .models import User
from django.utils import timezone
from django.core.mail import send_mail

class ActivationView(APIView):
    def get(self, request, activation_code):
        user = User.objects.filter(activation_code=activation_code, activation_expiry__gt=timezone.now()).first()
        if not user:
            return JsonResponse({'error': 'Invalid or expired activation code.'}, status=status.HTTP_400_BAD_REQUEST)
        return render(request, 'activation_form.html', {'activation_code': activation_code})

    def post(self, request, activation_code):
        user = User.objects.filter(activation_code=activation_code).first()
        if not user:
            return JsonResponse({'error': 'Invalid activation code.'}, status=status.HTTP_400_BAD_REQUEST)

        new_password = request.data.get('new_password')
        confirm_password = request.data.get('confirm_password')

        if new_password != confirm_password:
            return JsonResponse({'error': 'Passwords do not match.'}, status=status.HTTP_400_BAD_REQUEST)

        if len(new_password) < 8:  # Example password criteria
            return JsonResponse({'error': 'Password must be at least 8 characters long.'}, status=status.HTTP_400_BAD_REQUEST)

        user.set_password(new_password)
        user.activation_code = None  # Invalidate the activation code
        user.save()
        return JsonResponse({'message': 'Account activated successfully. You can now log in.'}, status=status.HTTP_200_OK)

class ForgotPasswordView(APIView):
    def get(self, request):
        return render(request, 'forgot_password.html')

    def post(self, request):
        serializer = ForgotPasswordSerializer(data=request.data)
        if serializer.is_valid():
            email = serializer.validated_data['email']
            user = User.objects.filter(email=email).first()
            if not user:
                return JsonResponse({'error': 'Email not found.'}, status=status.HTTP_404_NOT_FOUND)

            reset_link = f"http://example.com/reset_password/{user.reset_token}"
            send_mail('Password Reset', f'Click the link to reset your password: {reset_link}', 'from@example.com', [email])
            return JsonResponse({'message': 'Password reset link sent to your email.'}, status=status.HTTP_200_OK)

        return JsonResponse({'error': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)