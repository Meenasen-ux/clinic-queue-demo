from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)

    queue_entries = relationship("QueueEntry", back_populates="doctor")

class QueueEntry(Base):
    __tablename__ = "queues"

    id = Column(Integer, primary_key=True, index=True)
    token = Column(Integer, index=True)
    status = Column(String, default="waiting")  # waiting / serving / done
    doctor_id = Column(Integer, ForeignKey("doctors.id"))

    doctor = relationship("Doctor", back_populates="queue_entries")


class Setting(Base):
    __tablename__ = "settings"

    key = Column(String, primary_key=True)
    value = Column(String)
