from sqlalchemy import Column, String, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
import hashlib
import os

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'

    id = Column(String, primary_key=True, index=True)
    activation_code = Column(String, unique=True, index=True)
    is_active = Column(Boolean, default=False)
    password = Column(String)

    def validate_activation_code(self, code: str) -> bool:
        return self.activation_code == code

    def update_password(self, new_password: str) -> None:
        self.password = self.hash_password(new_password)

    @staticmethod
    def hash_password(password: str) -> str:
        salt = os.urandom(16)
        hashed_password = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000)
        return salt + hashed_password

def create_user(session: Session, user_id: str, activation_code: str, password: str) -> User:
    new_user = User(id=user_id, activation_code=activation_code, password=User.hash_password(password))
    session.add(new_user)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise ValueError("User with this ID already exists.")
    return new_user