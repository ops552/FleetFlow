from sqlalchemy import Column, Integer, String, DateTime, Boolean
from datetime import datetime

from app.models.base import Base


class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)

    registration_number = Column(String, unique=True, nullable=False)
    vehicle_type = Column(String, nullable=False)  # truck, van, bakkie, etc

    capacity_kg = Column(Integer, nullable=True)

    is_active = Column(Boolean, default=True)
    is_available = Column(Boolean, default=True)

    created_at = Column(DateTime, default=datetime.utcnow)