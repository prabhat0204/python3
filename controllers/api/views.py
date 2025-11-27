from flask import Blueprint, request, jsonify, render_template
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, scoped_session
import logging
import re

Base = declarative_base()
engine = create_engine('sqlite:///database.db')
Session = scoped_session(sessionmaker(bind=engine))

new_client_user_view = Blueprint('new_client_user_view', __name__)

class ClientUser(Base):
    __tablename__ = 'client_users'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)

Base.metadata.create_all(engine)

def is_valid_email(email: str) -> bool:
    return re.match(r"[^@]+@[^@]+\.[^@]+", email) is not None

@new_client_user_view.route('/client_user', methods=['GET', 'POST'])
def handle_client_user():
    if request.method == 'GET':
        return render_template('create_client_user.html')

    if request.method == 'POST':
        data = request.get_json()
        name = data.get('name')
        email = data.get('email')

        if not name or not email:
            logging.warning('Unauthorized access attempt with missing data')
            return jsonify({'error': 'Name and email are required.'}), 400

        if not is_valid_email(email):
            logging.warning('Unauthorized access attempt with invalid email format')
            return jsonify({'error': 'Invalid email format.'}), 400

        session = Session()
        try:
            if session.query(ClientUser).filter_by(email=email).first():
                logging.warning('Unauthorized access attempt with existing email')
                return jsonify({'error': 'Email already exists.'}), 400

            new_user = ClientUser(name=name, email=email)
            session.add(new_user)
            session.commit()

            return jsonify({
                'id': new_user.id,
                'name': new_user.name,
                'email': new_user.email
            }), 201
        except Exception as e:
            session.rollback()
            logging.error(f'Error occurred: {e}')
            return jsonify({'error': 'An error occurred while creating the user.'}), 500
        finally:
            session.close()