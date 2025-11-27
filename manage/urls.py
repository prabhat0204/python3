from django.urls import path
from .views import (
    create_budget,
    edit_budget,
    add_project_stage,
    request_budget_change,
    approve_budget_change,
    decline_budget_change,
)

urlpatterns = [
    path('budget/create/', create_budget, name='create_budget'),
    path('budget/edit/<int:id>/', edit_budget, name='edit_budget'),
    path('budget/stage/add/', add_project_stage, name='add_project_stage'),
    path('budget/change/request/', request_budget_change, name='request_budget_change'),
    path('budget/change/approve/<int:id>/', approve_budget_change, name='approve_budget_change'),
    path('budget/change/decline/<int:id>/', decline_budget_change, name='decline_budget_change'),
]