from sqlalchemy import Column, Integer, String, Boolean, Enum, Date, Float
from sqlalchemy.ext.declarative import declarative_base
import enum

Base = declarative_base()

class PriorityEnum(str, enum.Enum):
    high = 'high'
    medium = 'medium'
    low = 'low'

class StatusEnum(str, enum.Enum):
    active = 'active'
    pending = 'pending'
    completed = 'completed'

class Task(Base):
    __tablename__ = 'tasks'
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    completed = Column(Boolean, default=False)
    priority = Column(Enum(PriorityEnum), nullable=False)

class Project(Base):
    __tablename__ = 'projects'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    progress = Column(Float, default=0)
    deadline = Column(String, nullable=False)
    status = Column(Enum(StatusEnum), nullable=False)
