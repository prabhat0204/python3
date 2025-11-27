from flask import Blueprint, request, jsonify
from sqlalchemy.orm import Session
from models import UserProjectRole, Project, Currency, Budget, TimeEntry
from database import get_db
from pydantic import BaseModel, constr
from typing import List, Optional
from datetime import datetime

budget_management_bp = Blueprint('budget_management', __name__)

class UserProjectRoleCreate(BaseModel):
    user_id: int
    project_id: int
    role: constr(min_length=1)

class CurrencyCodeRequest(BaseModel):
    project_id: int
    client_id: int

class ProjectDataRequest(BaseModel):
    project_id: int

class BudgetManagementRequest(BaseModel):
    project_id: int
    area_budget: float

class ProjectStatusReportRequest(BaseModel):
    project_id: int
    start_date: datetime
    end_date: datetime

class TimeEntriesRequest(BaseModel):
    project_id: int
    area_id: Optional[int] = None

@budget_management_bp.route('/user_project_role', methods=['POST'])
def create_user_project_role():
    data = request.json
    role_data = UserProjectRoleCreate(**data)
    with get_db() as session: 
        new_role = UserProjectRole(user_id=role_data.user_id, project_id=role_data.project_id, role=role_data.role)
        session.add(new_role)
        session.commit()
    return jsonify({"message": "User project role created successfully"}), 201

@budget_management_bp.route('/user_project_role/<int:id>', methods=['DELETE'])
def delete_user_project_role(id: int):
    with get_db() as session:
        role = session.query(UserProjectRole).filter_by(id=id).first()
        if not role:
            return jsonify({"error": "Role not found"}), 404
        session.delete(role)
        session.commit()
    return jsonify({"message": "User project role deleted successfully"}), 200

@budget_management_bp.route('/currency_code', methods=['POST'])
def get_currency_code():
    data = request.json
    currency_request = CurrencyCodeRequest(**data)
    with get_db() as session:
        currency = session.query(Currency).filter_by(project_id=currency_request.project_id, client_id=currency_request.client_id).first()
        if not currency:
            return jsonify({"error": "Currency not found"}), 404
        return jsonify({"currency_code": currency.code}), 200

@budget_management_bp.route('/project_data', methods=['POST'])
def get_project_data():
    data = request.json
    project_request = ProjectDataRequest(**data)
    with get_db() as session:
        project = session.query(Project).filter_by(id=project_request.project_id).first()
        if not project:
            return jsonify({"error": "Project not found"}), 404
        if not hasattr(project, 'get_budget_statistics') or not hasattr(project, 'get_task_details'):
            return jsonify({"error": "Project methods not available"}), 500
        budget_stats = project.get_budget_statistics()
        task_details = project.get_task_details()
    return jsonify({"budget_statistics": budget_stats, "task_details": task_details}), 200

@budget_management_bp.route('/budget_management', methods=['POST'])
def manage_budget():
    data = request.json
    budget_request = BudgetManagementRequest(**data)
    with get_db() as session:
        budget = session.query(Budget).filter_by(project_id=budget_request.project_id).first()
        if not budget:
            return jsonify({"error": "Budget not found"}), 404
        budget.area_budget = budget_request.area_budget
        session.commit()
    return jsonify({"message": "Budget updated successfully"}), 200

@budget_management_bp.route('/project_status_report', methods=['POST'])
def project_status_report():
    data = request.json
    report_request = ProjectStatusReportRequest(**data)
    if report_request.start_date >= report_request.end_date:
        return jsonify({"error": "Start date must be before end date"}), 400
    # Schedule email notification logic here
    return jsonify({"message": "Project status report scheduled successfully"}), 200

@budget_management_bp.route('/time_entries', methods=['POST'])
def get_time_entries():
    data = request.json
    time_entries_request = TimeEntriesRequest(**data)
    with get_db() as session:
        query = session.query(TimeEntry).filter_by(project_id=time_entries_request.project_id)
        if time_entries_request.area_id:
            query = query.filter_by(area_id=time_entries_request.area_id)
        time_entries = query.all()
    return jsonify({"time_entries": [entry.to_dict() for entry in time_entries]}), 200