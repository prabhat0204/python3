import pytest
from flask import Flask, jsonify
from flask.testing import FlaskClient
from budget_management import create_app, db
from budget_management.models import Budget

@pytest.fixture
def app() -> Flask:
    app = create_app()
    with app.app_context():
        db.create_all()
    yield app
    with app.app_context():
        db.drop_all()

@pytest.fixture
def client(app: Flask) -> FlaskClient:
    return app.test_client()

def test_create_budget(client: FlaskClient):
    response = client.post('/api/budgets', json={'name': 'Test Budget', 'amount': 1000})
    assert response.status_code == 201
    assert response.json['message'] == 'Budget created successfully'

def test_create_budget_invalid(client: FlaskClient):
    response = client.post('/api/budgets', json={'name': '', 'amount': -100})
    assert response.status_code == 400
    assert response.json['message'] == 'Invalid input'

def test_get_budget(client: FlaskClient):
    client.post('/api/budgets', json={'name': 'Test Budget', 'amount': 1000})
    response = client.get('/api/budgets/1')
    assert response.status_code == 200
    assert response.json['name'] == 'Test Budget'

def test_get_budget_not_found(client: FlaskClient):
    response = client.get('/api/budgets/999')
    assert response.status_code == 404
    assert response.json['message'] == 'Budget not found'

def test_update_budget(client: FlaskClient):
    client.post('/api/budgets', json={'name': 'Test Budget', 'amount': 1000})
    response = client.put('/api/budgets/1', json={'name': 'Updated Budget', 'amount': 1500})
    assert response.status_code == 200
    assert response.json['message'] == 'Budget updated successfully'

def test_update_budget_not_found(client: FlaskClient):
    response = client.put('/api/budgets/999', json={'name': 'Updated Budget', 'amount': 1500})
    assert response.status_code == 404
    assert response.json['message'] == 'Budget not found'

def test_delete_budget(client: FlaskClient):
    client.post('/api/budgets', json={'name': 'Test Budget', 'amount': 1000})
    response = client.delete('/api/budgets/1')
    assert response.status_code == 200
    assert response.json['message'] == 'Budget deleted successfully'

def test_delete_budget_not_found(client: FlaskClient):
    response = client.delete('/api/budgets/999')
    assert response.status_code == 404
    assert response.json['message'] == 'Budget not found'