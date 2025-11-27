from django.urls import path
from .views import NewClientUserView

urlpatterns = [
    path('api/new_client_user/', NewClientUserView.as_view(), name='new_client_user'),
]