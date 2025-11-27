from flask import Blueprint, request, jsonify
from sqlalchemy.orm import Session
from models import TimeEntry, Project, ProjectArea
from database import get_db

time_entries_bp = Blueprint('time_entries', __name__)

@time_entries_bp.route('/projects/<int:project_id>/time_entries', methods=['GET'])
def get_time_entries_for_project(project_id: int):
    db: Session = get_db()
    try:
        time_entries = db.query(TimeEntry).filter(TimeEntry.project_id == project_id).all()
        if not time_entries:
            return jsonify({"message": "No time entries found for this project."}), 404
        return jsonify([entry.to_dict() for entry in time_entries]), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@time_entries_bp.route('/projects/<int:project_id>/areas/<int:area_id>/time_entries', methods=['GET'])
def get_time_entries_for_project_area(project_id: int, area_id: int):
    db: Session = get_db()
    try:
        time_entries = db.query(TimeEntry).filter(
            TimeEntry.project_id == project_id,
            TimeEntry.project_area_id == area_id
        ).all()
        if not time_entries:
            return jsonify({"message": "No time entries found for this project area."}), 404
        return jsonify([entry.to_dict() for entry in time_entries]), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500