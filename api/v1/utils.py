from datetime import datetime
from typing import Optional, Dict, Any
from flask import jsonify
from sqlalchemy.orm import Session
from models import Progress  # Assuming Progress is the model for daily progress data

def validate_date_range(start_date: str, end_date: str) -> bool:
    try:
        start = datetime.strptime(start_date, '%Y-%m-%d')
        end = datetime.strptime(end_date, '%Y-%m-%d')
        return start <= end
    except ValueError:
        return False

def get_daily_progress(worker_id: int, date: str, db: Session) -> Optional[Dict[str, Any]]:
    try:
        progress = db.query(Progress).filter_by(worker_id=worker_id, date=date).first()
        if progress:
            return {
                "worker_id": progress.worker_id,
                "date": progress.date,
                "progress": progress.progress
            }
        return None
    except Exception as e:
        return jsonify({"error": str(e)}), 500