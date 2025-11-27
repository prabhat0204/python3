import pytest
from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_testing import TestCase

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
db = SQLAlchemy(app)

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    is_active = db.Column(db.Boolean, default=False)

@app.route('/project/<int:project_id>', methods=['GET'])
def project_get(project_id):
    project = Project.query.get(project_id)
    if project is None:
        return jsonify({'error': 'Project not found'}), 404
    return jsonify({'id': project.id, 'name': project.name})

@app.route('/suspend_key/<string:key>', methods=['POST'])
def suspend_key(key):
    if not key:
        return jsonify({'error': 'Invalid API key'}), 400
    return jsonify({'message': 'API key suspended successfully'}), 200

@app.route('/activate_user/<int:user_id>', methods=['POST'])
def activate_user(user_id):
    user = User.query.get(user_id)
    if user is None:
        return jsonify({'error': 'User not found'}), 404
    if user.is_active:
        return jsonify({'error': 'User already active'}), 400
    user.is_active = True
    return jsonify({'message': 'User activated successfully'}), 200

class ProjectGetTests(TestCase):
    def create_app(self):
        return app

    def setUp(self):
        db.create_all()
        db.session.add(Project(name='Test Project'))
        db.session.commit()

    def tearDown(self):
        db.session.remove()
        db.drop_all()

    def test_valid_project_id(self):
        response = self.client.get('/project/1')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {'id': 1, 'name': 'Test Project'})

    def test_invalid_project_id(self):
        response = self.client.get('/project/999')
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json, {'error': 'Project not found'})

class SuspendKeyViewTests(TestCase):
    def create_app(self):
        return app

    def test_valid_suspend_key(self):
        response = self.client.post('/suspend_key/valid_key')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {'message': 'API key suspended successfully'})

    def test_invalid_suspend_key(self):
        response = self.client.post('/suspend_key/')
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json, {'error': 'Invalid API key'})

class UserActivationTests(TestCase):
    def create_app(self):
        return app

    def setUp(self):
        db.create_all()
        db.session.add(User(id=1, is_active=False))
        db.session.commit()

    def tearDown(self):
        db.session.remove()
        db.drop_all()

    def test_valid_activation(self):
        response = self.client.post('/activate_user/1')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {'message': 'User activated successfully'})

    def test_missing_user_id(self):
        response = self.client.post('/activate_user/999')
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json, {'error': 'User not found'})

    def test_already_active_user(self):
        user = User(id=2, is_active=True)
        db.session.add(user)
        db.session.commit()
        response = self.client.post('/activate_user/2')
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json, {'error': 'User already active'})