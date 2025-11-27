from django.urls import path, include
from .views import InvoiceViewSet

urlpatterns = [
    path('invoices/', InvoiceViewSet.as_view({'get': 'retrieve'}), name='invoice-retrieve'),
]