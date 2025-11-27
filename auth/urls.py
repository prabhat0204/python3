from django.urls import path
from .views import activate_account, ForgotPasswordView

urlpatterns = [
    path('auth/activate/<str:activation_code>/', activate_account, name='activate_account'),
    path('auth/forgot/', ForgotPasswordView.as_view(), name='forgot_password'),
]