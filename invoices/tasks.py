from celery import Celery
from flask import Flask, jsonify
from sqlalchemy import create_engine, Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import sessionmaker, relationship, declarative_base
from sqlalchemy.exc import SQLAlchemyError
import smtplib
from email.mime.text import MIMEText

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///invoices.db'
engine = create_engine(app.config['SQLALCHEMY_DATABASE_URI'])
Session = sessionmaker(bind=engine)
Base = declarative_base()
celery = Celery(app.name, broker='redis://localhost:6379/0')

class User(Base):
    __tablename__ = 'user'
    id = Column(Integer, primary_key=True)
    email = Column(String, nullable=False)
    opted_in = Column(Boolean, default=False)
    notifications = relationship('Notification', backref='user')

class Notification(Base):
    __tablename__ = 'notification'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('user.id'), nullable=False)
    message = Column(String, nullable=False)

Base.metadata.create_all(engine)

@celery.task
def send_invoice_status_update(user_id, message):
    session = Session()
    try:
        user = session.query(User).get(user_id)
        if user and user.opted_in:
            notification = Notification(user_id=user.id, message=message)
            session.add(notification)
            session.commit()
            send_email_notification(user.email, message)
    except SQLAlchemyError as e:
        session.rollback()
        print(f"Database error: {e}")
    finally:
        session.close()

def send_email_notification(email, message):
    msg = MIMEText(message)
    msg['Subject'] = 'Invoice Status Update'
    msg['From'] = 'noreply@example.com'
    msg['To'] = email

    with smtplib.SMTP('localhost') as server:
        server.send_message(msg)

if __name__ == '__main__':
    app.run()