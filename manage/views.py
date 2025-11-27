from flask import Blueprint, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from marshmallow import Schema, fields, ValidationError
from flask_jwt_extended import jwt_required, get_jwt_identity

db = SQLAlchemy()
manage_bp = Blueprint('manage', __name__)

class Budget(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    change_requests = db.relationship('ChangeRequest', backref='budget', lazy=True)

class ChangeRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    budget_id = db.Column(db.Integer, db.ForeignKey('budget.id'), nullable=False)
    requested_amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default='pending')

class BudgetSerializer(Schema):
    name = fields.Str(required=True)
    amount = fields.Float(required=True)

class ChangeRequestSerializer(Schema):
    requested_amount = fields.Float(required=True)

@manage_bp.route('/budgets', methods=['POST'])
@jwt_required()
def create_budget():
    user_id = get_jwt_identity()
    json_data = request.get_json()
    try:
        data = BudgetSerializer().load(json_data)
    except ValidationError as err:
        return jsonify(err.messages), 400

    budget = Budget(name=data['name'], amount=data['amount'])
    db.session.add(budget)
    db.session.commit()
    return jsonify({"message": "Budget created", "id": budget.id}), 201

@manage_bp.route('/budgets/<int:budget_id>', methods=['PUT'])
@jwt_required()
def edit_budget(budget_id):
    json_data = request.get_json()
    try:
        data = BudgetSerializer().load(json_data)
    except ValidationError as err:
        return jsonify(err.messages), 400

    budget = Budget.query.get(budget_id)
    if not budget:
        return jsonify({"message": "Budget not found"}), 404

    budget.name = data['name']
    budget.amount = data['amount']
    db.session.commit()
    return jsonify({"message": "Budget updated"}), 200

@manage_bp.route('/budgets/<int:budget_id>', methods=['DELETE'])
@jwt_required()
def delete_budget(budget_id):
    budget = Budget.query.get(budget_id)
    if not budget:
        return jsonify({"message": "Budget not found"}), 404

    db.session.delete(budget)
    db.session.commit()
    return jsonify({"message": "Budget deleted"}), 200

@manage_bp.route('/budgets/<int:budget_id>/change-request', methods=['POST'])
@jwt_required()
def request_budget_change(budget_id):
    json_data = request.get_json()
    try:
        data = ChangeRequestSerializer().load(json_data)
    except ValidationError as err:
        return jsonify(err.messages), 400

    budget = Budget.query.get(budget_id)
    if not budget:
        return jsonify({"message": "Budget not found"}), 404

    change_request = ChangeRequest(budget_id=budget_id, requested_amount=data['requested_amount'])
    db.session.add(change_request)
    db.session.commit()
    return jsonify({"message": "Change request submitted", "id": change_request.id}), 201

@manage_bp.route('/budgets/<int:budget_id>/approve', methods=['POST'])
@jwt_required()
def approve_budget_change(budget_id):
    change_request = ChangeRequest.query.filter_by(budget_id=budget_id, status='pending').first()
    if not change_request:
        return jsonify({"message": "No pending change request found"}), 404

    change_request.status = 'approved'
    db.session.commit()
    return jsonify({"message": "Budget change approved"}), 200

@manage_bp.route('/budgets/<int:budget_id>/decline', methods=['POST'])
@jwt_required()
def decline_budget_change(budget_id):
    change_request = ChangeRequest.query.filter_by(budget_id=budget_id, status='pending').first()
    if not change_request:
        return jsonify({"message": "No pending change request found"}), 404

    change_request.status = 'declined'
    db.session.commit()
    return jsonify({"message": "Budget change declined"}), 200