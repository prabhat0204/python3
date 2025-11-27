from sqlalchemy import Column, Integer, String, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.exc import IntegrityError

Base = declarative_base()

class UserProjectRole(Base):
    __tablename__ = 'user_project_roles'

    user_id = Column(Integer, ForeignKey('users.id'), primary_key=True)
    project_id = Column(Integer, ForeignKey('projects.id'), primary_key=True)
    role_id = Column(Integer, ForeignKey('roles.id'))

    user = relationship("User", back_populates="project_roles")
    project = relationship("Project", back_populates="user_roles")
    role = relationship("Role")

    def validate(self):
        if not self.user_id or not self.project_id or not self.role_id:
            raise ValueError("User ID, Project ID, and Role ID must be provided.")

    def delete_association(self, session):
        try:
            session.delete(self)
            session.commit()
        except IntegrityError:
            session.rollback()
            raise ValueError("Error deleting association.")

class Budget(Base):
    __tablename__ = 'budgets'

    id = Column(Integer, primary_key=True)
    project_id = Column(Integer, ForeignKey('projects.id'))
    budget_data = Column(JSON)
    currency_code = Column(String(3))

    project = relationship("Project", back_populates="budgets")

    def validate_budget_data(self):
        if not isinstance(self.budget_data, dict):
            raise ValueError("Budget data must be a dictionary.")
        if not self.currency_code:
            raise ValueError("Currency code must be provided.")

class Project(Base):
    __tablename__ = 'projects'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    client_id = Column(Integer, ForeignKey('clients.id'))
    status = Column(String)

    client = relationship("Client", back_populates="projects")
    budgets = relationship("Budget", back_populates="project")
    user_roles = relationship("UserProjectRole", back_populates="project")

class Client(Base):
    __tablename__ = 'clients'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)

    projects = relationship("Project", back_populates="client")