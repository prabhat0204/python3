from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ApiKeyViewSet, BudgetStatisticsView, ProjectStatusReportView, JobRatesExportView, CreateNewProjectView, ProjectAreaView, SendPSRView, UserSelectionView, ManageActionView, XeroView, SyncTogglUsersView

router = DefaultRouter()
router.register(r'keys', ApiKeyViewSet, basename='apikey')
urlpatterns = [
    path('api/keys/', include(router.urls)),
    path('api/budget-statistics/', BudgetStatisticsView.as_view(), name='budget-statistics'),
    path('api/project-status-report/', ProjectStatusReportView.as_view(), name='project-status-report'),
    path('api/jobRatesExport/', JobRatesExportView.as_view(), name='job-rates-export'),
    path('api/manage/create_new_project/', CreateNewProjectView.as_view(), name='create-new-project'),
    path('api/project/area/<int:id>/', ProjectAreaView.as_view(), name='project-area'),
    path('api/v1/projects/send_psr/', SendPSRView.as_view(), name='send-psr'),
    path('api/v1/projects/users/', UserSelectionView.as_view(), name='user-selection'),
    path('api/manage/action/', ManageActionView.as_view(), name='manage-action'),
    path('api/v1/xero/', XeroView.as_view(), name='xero'),
    path('api/sync-toggl-users/', SyncTogglUsersView.as_view(), name='sync-toggl-users'),
]