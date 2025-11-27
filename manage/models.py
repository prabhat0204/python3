from datetime import datetime
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Budget(Base):
    __tablename__ = 'budgets'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=False)
    audit_trail = Column(String, nullable=True)

    project_stages = relationship("ProjectStage", back_populates="budget")
    change_requests = relationship("BudgetChangeRequest", back_populates="budget")

    def add_audit_entry(self, entry: str):
        if self.audit_trail:
            self.audit_trail += f"; {entry}"
        else:
            self.audit_trail = entry

class ProjectStage(Base):
    __tablename__ = 'project_stages'

    id = Column(Integer, primary_key=True)
    stage_name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    budget_id = Column(Integer, ForeignKey('budgets.id'))

    budget = relationship("Budget", back_populates="project_stages")

class BudgetChangeRequest(Base):
    __tablename__ = 'budget_change_requests'

    id = Column(Integer, primary_key=True)
    budget_id = Column(Integer, ForeignKey('budgets.id'))
    change_description = Column(String, nullable=False)
    status = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    budget = relationship("Budget", back_populates="change_requests")