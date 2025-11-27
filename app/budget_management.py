from flask import Blueprint, request, jsonify, g
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import IntegrityError
from marshmallow import Schema, fields, ValidationError
from typing import Dict, Any

db = SQLAlchemy()
budget_management_bp = Blueprint('budget_management', __name__)

class Budget(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    project_area = db.Column(db.String(100), nullable=False)
    amount = db.Column(db.Float, nullable=False)

class BudgetSchema(Schema):
    project_area = fields.Str(required=True)
    amount = fields.Float(required=True)

budget_schema = BudgetSchema()

def authorize_user() -> bool:
    # Placeholder for actual authorization logic
    return True

@budget_management_bp.route('/budgets', methods=['POST'])
def create_budget() -> Dict[str, Any]:
    if not authorize_user():
        return jsonify({"message": "Unauthorized"}), 403

    json_data = request.get_json()
    try:
        data = budget_schema.load(json_data)
    except ValidationError as err:
        return jsonify(err.messages), 400

    new_budget = Budget(project_area=data['project_area'], amount=data['amount'])
    try:
        db.session.add(new_budget)
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({"message": "Budget for this project area already exists."}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": "An error occurred while creating the budget.", "error": str(e)}), 500

    return jsonify({"message": "Budget created successfully.", "id": new_budget.id}), 201

@budget_management_bp.route('/budgets/<int:budget_id>', methods=['PUT'])
def update_budget(budget_id: int) -> Dict[str, Any]:
    if not authorize_user():
        return jsonify({"message": "Unauthorized"}), 403

    json_data = request.get_json()
    try:
        data = budget_schema.load(json_data)
    except ValidationError as err:
        return jsonify(err.messages), 400

    budget = Budget.query.get(budget_id)
    if not budget:
        return jsonify({"message": "Budget not found."}), 404

    budget.project_area = data['project_area']
    budget.amount = data['amount']
    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": "An error occurred while updating the budget.", "error": str(e)}), 500

    return jsonify({"message": "Budget updated successfully."}), 200