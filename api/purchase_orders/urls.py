from django.urls import path
from .views import PurchaseOrderListView, PurchaseOrderDetailView

urlpatterns = [
    path('', PurchaseOrderListView.as_view(), name='purchase_order_list'),
    path('<int:pk>/', PurchaseOrderDetailView.as_view(), name='purchase_order_detail'),
]