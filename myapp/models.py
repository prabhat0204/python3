from datetime import datetime
from sqlalchemy import Column, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

Base = declarative_base()

class UnauthorizedAccessLog(Base):
    __tablename__ = 'unauthorized_access_logs'

    id = Column(String, primary_key=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    ip_address = Column(String, nullable=False)
    requested_url = Column(String, nullable=False)

    def __init__(self, ip_address: str, requested_url: str):
        self.ip_address = ip_address
        self.requested_url = requested_url

    @classmethod
    def log_access(cls, session, ip_address: str, requested_url: str):
        log_entry = cls(ip_address=ip_address, requested_url=requested_url)
        session.add(log_entry)
        session.commit()

# Database setup
engine = create_engine('sqlite:///myapp.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)