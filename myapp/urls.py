from django.urls import path
from .views import error_403_view

urlpatterns = [
    path('errors/403/', error_403_view, name='error_403'),
]