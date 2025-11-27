from django.urls import path
from .views import ClientListView, TimeView

urlpatterns = [
    path('api/v1/clients', ClientListView.as_view(), name='client-list'),
    path('api/v1/time', TimeView.as_view(), name='time'),
]