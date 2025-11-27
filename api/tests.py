import pytest
from flask import Flask
from flask.testing import FlaskClient
from api import create_app
from api.models import User
from api.routes import sync_toggl_users

@pytest.fixture
def app() -> Flask:
    app = create_app()
    yield app

@pytest.fixture
def client(app: Flask) -> FlaskClient:
    return app.test_client()

def test_sync_toggl_users_success(client: FlaskClient):
    response = client.post('/api/sync_toggl_users', json={'user_id': 1})
    assert response.status_code == 200
    assert response.json['message'] == 'Users synchronized successfully'

def test_sync_toggl_users_api_failure(client: FlaskClient, mocker):
    mocker.patch('api.routes.toggl_api.sync_users', side_effect=Exception('API call failed'))
    response = client.post('/api/sync_toggl_users', json={'user_id': 1})
    assert response.status_code == 500
    assert response.json['error'] == 'API call failed'

def test_sync_toggl_users_db_failure(client: FlaskClient, mocker):
    mocker.patch('api.routes.User.update', side_effect=Exception('Database update failed'))
    response = client.post('/api/sync_toggl_users', json={'user_id': 1})
    assert response.status_code == 500
    assert response.json['error'] == 'Database update failed'

def test_sync_toggl_users_invalid_data(client: FlaskClient):
    response = client.post('/api/sync_toggl_users', json={'invalid_key': 'value'})
    assert response.status_code == 400
    assert response.json['error'] == 'Invalid data provided'

def test_sync_toggl_users_security(client: FlaskClient, mocker):
    mocker.patch('api.routes.toggl_api.sync_users', return_value={'user_id': 1, 'token': 'sensitive_data'})
    response = client.post('/api/sync_toggl_users', json={'user_id': 1})
    assert 'sensitive_data' not in response.json['data']