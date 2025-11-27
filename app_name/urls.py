from django.urls import path
from .views import PasswordResetView, DashboardView

urlpatterns = [
    path('api/reset-password/', PasswordResetView.as_view(), name='reset-password'),
    path('api/dashboard/', DashboardView.as_view(), name='dashboard'),
]