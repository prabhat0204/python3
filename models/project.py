from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Session
import logging

Base = declarative_base()

class Project(Base):
    __tablename__ = 'projects'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    budget_notes = Column(String, nullable=True)
    budget_value = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def check_user_access(self, user_id: int) -> bool:
        # Placeholder for user access logic
        return True

    def update_budget(self, new_budget_value: float, new_budget_notes: str):
        old_budget_value = self.budget_value
        self.budget_value = new_budget_value
        self.budget_notes = new_budget_notes
        self.log_budget_change(old_budget_value, new_budget_value)

    def log_budget_change(self, old_budget_value: float, new_budget_value: float):
        logging.info(f"Budget changed from {old_budget_value} to {new_budget_value} at {datetime.utcnow()}")