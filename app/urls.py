from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ScheduleView,
    RetrieveTasksView,
    SupplierViewSet,
    NoteViewSet,
    ClientProjectInfoView,
    BudgetManagementView,
    AddTaskView,
    TaskScheduleView,
    DigestView,
    TaskCreateView,
    SyncWorkspacesView,
    SyncWorkspacesUsersView,
    SyncProjectsView,
)

router = DefaultRouter()
router.register(r'notes', NoteViewSet, basename='note')

urlpatterns = [
    path('api/tasks/schedule/', ScheduleView.as_view(), name='schedule'),
    path('api/tasks/', RetrieveTasksView.as_view(), name='retrieve-tasks'),
    path('api/suppliers/', SupplierViewSet.as_view({'post': 'create'}), name='supplier-create'),
    path('api/client-project-info/<int:clientId>/', ClientProjectInfoView.as_view(), name='client-project-info'),
    path('api/v1/projects/budget/', BudgetManagementView.as_view(), name='budget-management'),
    path('api/tasks/add/', AddTaskView.as_view(), name='add-task'),
    path('api/tasks/schedule/', TaskScheduleView.as_view(), name='task-schedule'),
    path('api/digest/', DigestView.as_view(), name='digest'),
    path('task/add_task/', TaskCreateView.as_view(), name='task-create'),
    path('api/sync_workspaces/', SyncWorkspacesView.as_view(), name='sync-workspaces'),
    path('api/sync_workspaces_users/', SyncWorkspacesUsersView.as_view(), name='sync-workspaces-users'),
    path('api/sync_projects/', SyncProjectsView.as_view(), name='sync-projects'),
    path('', include(router.urls)),
]