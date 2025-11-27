from datetime import datetime
from typing import Optional
from sqlalchemy import Column, String, Integer, ForeignKey, DateTime, Text, Numeric
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.exc import IntegrityError

Base = declarative_base()

class UnauthorizedAccessLog(Base):
    __tablename__ = 'unauthorized_access_log'

    id = Column(Integer, primary_key=True)
    requested_uri = Column(String, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    ip_address = Column(String, nullable=False)

    @classmethod
    def save_unauthorized_access_attempt(cls, session, requested_uri: str, ip_address: str):
        log_entry = cls(requested_uri=requested_uri, ip_address=ip_address)
        session.add(log_entry)
        session.commit()

class Financials(Base):
    __tablename__ = 'financials'

    id = Column(Integer, primary_key=True)
    branch = Column(String, nullable=False)
    currency = Column(String, nullable=False)
    tax_rate = Column(Numeric, nullable=False)
    payment_terms = Column(String, nullable=False)

class Address(Base):
    __tablename__ = 'addresses'

    id = Column(Integer, primary_key=True)
    postal_address = Column(Text, nullable=False)
    physical_address = Column(Text, nullable=False)

class Client(Base):
    __tablename__ = 'clients'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    code = Column(String, unique=True, nullable=False)
    known_as = Column(String, nullable=True)
    website = Column(String, nullable=True)
    financials = relationship("Financials", backref="clients", uselist=False)
    addresses = relationship("Address", backref="clients", uselist=False)
    users = relationship("User", backref="client")

    def __init__(self, name: str, code: str, known_as: Optional[str], website: Optional[str], financials: Financials, addresses: Address):
        self.name = name
        self.code = code
        self.known_as = known_as
        self.website = website
        self.financials = financials
        self.addresses = addresses

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    client_id = Column(Integer, ForeignKey('clients.id'))
    username = Column(String, nullable=False)
    email = Column(String, nullable=False)

    client = relationship("Client", backref="users")

    def __init__(self, client_id: int, username: str, email: str):
        self.client_id = client_id
        self.username = username
        self.email = email

    @classmethod
    def create_user(cls, session, client_id: int, username: str, email: str):
        user = cls(client_id=client_id, username=username, email=email)
        session.add(user)
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
            raise ValueError("User with this username or email already exists.")