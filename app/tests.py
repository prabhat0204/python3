import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from .models import Project, Task, Note, User

@pytest.mark.django_db
class TestEndpoints:
    def setup_method(self):
        self.client = APIClient()
        self.project = Project.objects.create(name="Test Project")
        self.task = Task.objects.create(project=self.project, status="completed")
        self.valid_url = reverse('task-list')  # Adjust according to your URL configuration

    def test_valid_request(self):
        response = self.client.get(self.valid_url, {'project_id': self.project.id, 'task_status': 'completed'})
        assert response.status_code == status.HTTP_200_OK

    def test_invalid_project_id(self):
        response = self.client.get(self.valid_url, {'project_id': 9999, 'task_status': 'completed'})
        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_no_tasks_found(self):
        response = self.client.get(self.valid_url, {'project_id': self.project.id, 'task_status': 'not_started'})
        assert response.status_code == status.HTTP_204_NO_CONTENT

    def test_unauthorized_access(self):
        response = self.client.get(self.valid_url)
        assert response.status_code == status.HTTP_403_FORBIDDEN


@pytest.mark.django_db
class TestNoteViewSet:
    def setup_method(self):
        self.client = APIClient()
        self.note = Note.objects.create(content="Test Note", user=User.objects.create(username="testuser"))

    def test_create_note_success(self):
        response = self.client.post(reverse('note-list'), {'content': 'New Note', 'user': self.note.user.id})
        assert response.status_code == status.HTTP_201_CREATED

    def test_update_note_success(self):
        response = self.client.put(reverse('note-detail', args=[self.note.id]), {'content': 'Updated Note'})
        assert response.status_code == status.HTTP_200_OK

    def test_delete_note_success(self):
        response = self.client.delete(reverse('note-detail', args=[self.note.id]))
        assert response.status_code == status.HTTP_204_NO_CONTENT

    def test_validation_error(self):
        response = self.client.post(reverse('note-list'), {'content': ''})
        assert response.status_code == status.HTTP_400_BAD_REQUEST


@pytest.mark.django_db
class TestSyncWorkspaces:
    def setup_method(self):
        self.client = APIClient()

    def test_sync_workspaces_success(self):
        response = self.client.post(reverse('sync-workspaces'))
        assert response.status_code == status.HTTP_200_OK

    def test_sync_workspaces_api_error(self):
        response = self.client.post(reverse('sync-workspaces'))
        assert response.status_code == status.HTTP_500_INTERNAL_SERVER_ERROR

    def test_sync_workspaces_unauthorized(self):
        response = self.client.post(reverse('sync-workspaces'))
        assert response.status_code == status.HTTP_403_FORBIDDEN


@pytest.mark.django_db
class TestSyncWorkspacesUsersView:
    def setup_method(self):
        self.client = APIClient()

    def test_sync_users_success(self):
        response = self.client.post(reverse('sync-workspaces-users'))
        assert response.status_code == status.HTTP_200_OK

    def test_sync_users_api_failure(self):
        response = self.client.post(reverse('sync-workspaces-users'))
        assert response.status_code == status.HTTP_500_INTERNAL_SERVER_ERROR

    def test_sync_users_data_mapping(self):
        response = self.client.post(reverse('sync-workspaces-users'))
        assert response.status_code == status.HTTP_200_OK
        # Additional assertions for user data mapping can be added here