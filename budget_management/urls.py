from django.urls import path
from .views import BudgetListView, BudgetDetailView, BudgetCreateView, BudgetUpdateView, BudgetDeleteView

urlpatterns = [
    path('budgets/', BudgetListView.as_view(), name='budget-list'),
    path('budgets/<int:pk>/', BudgetDetailView.as_view(), name='budget-detail'),
    path('budgets/create/', BudgetCreateView.as_view(), name='budget-create'),
    path('budgets/update/<int:pk>/', BudgetUpdateView.as_view(), name='budget-update'),
    path('budgets/delete/<int:pk>/', BudgetDeleteView.as_view(), name='budget-delete'),
]