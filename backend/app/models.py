from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from .database import Base

class Aircraft(Base):
    __tablename__ = 'aircraft'
    id = Column(Integer, primary_key=True)
    tail_number = Column(String, unique=True)
    model = Column(String)

class MaintenanceRecord(Base):
    __tablename__ = 'maintenance_records'
    id = Column(Integer, primary_key=True)
    aircraft_id = Column(Integer, ForeignKey('aircraft.id'))
    description = Column(Text)
    date = Column(DateTime)
    file_url = Column(String)
    aircraft = relationship('Aircraft')
