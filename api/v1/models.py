from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from database import Base, Session
from sqlalchemy.exc import SQLAlchemyError

class Client(Base):
    __tablename__ = 'clients'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    progress_entries = relationship("DailyProgress", order_by="DailyProgress.id", back_populates="client")

class DailyProgress(Base):
    __tablename__ = 'daily_progress'

    id = Column(Integer, primary_key=True, autoincrement=True)
    worker_id = Column(Integer, ForeignKey('clients.id'), nullable=False)
    date = Column(Date, nullable=False)
    progress_summary = Column(String, nullable=False)

    client = relationship("Client", back_populates="progress_entries")

def create_client(name: str) -> Client:
    session = Session()
    new_client = Client(name=name)
    try:
        session.add(new_client)
        session.commit()
        return new_client
    except SQLAlchemyError as e:
        session.rollback()
        raise e
    finally:
        session.close()

def create_daily_progress(worker_id: int, date: str, progress_summary: str) -> DailyProgress:
    session = Session()
    new_progress = DailyProgress(worker_id=worker_id, date=date, progress_summary=progress_summary)
    try:
        session.add(new_progress)
        session.commit()
        return new_progress
    except SQLAlchemyError as e:
        session.rollback()
        raise e
    finally:
        session.close()