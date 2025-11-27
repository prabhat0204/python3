from celery import Celery
from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import logging
from datetime import datetime, timedelta
from typing import List

DATABASE_URI = 'sqlite:///notifications.db'
engine = create_engine(DATABASE_URI)
Base = declarative_base()
Session = sessionmaker(bind=engine)

celery = Celery(__name__, broker='redis://localhost:6379/0')

class Notification(Base):
    __tablename__ = 'notifications'
    id = Column(Integer, primary_key=True)
    client_email = Column(String(120), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(engine)

@celery.task(bind=True)
def send_digest_email(self, client_email: str):
    try:
        # Logic to send email
        logging.info(f"Digest email sent to {client_email}")
    except Exception as e:
        logging.error(f"Failed to send digest email to {client_email}: {str(e)}")
        self.retry(exc=e)

@celery.task
def digest():
    time_frame = datetime.utcnow() - timedelta(days=1)
    session = Session()
    clients = session.query(Notification).filter(Notification.timestamp >= time_frame).all()
    for client in clients:
        send_digest_email.apply_async(args=[client.client_email], countdown=1800)
    session.close()

@celery.task(bind=True)
def send_budget_notification(self, project_leader_email: str, message: str):
    try:
        # Logic to send budget notification email
        logging.info(f"Budget notification sent to {project_leader_email}: {message}")
    except Exception as e:
        logging.error(f"Failed to send budget notification to {project_leader_email}: {str(e)}")
        self.retry(exc=e)