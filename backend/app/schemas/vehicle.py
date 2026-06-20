from pydantic import BaseModel
from typing import Optional


class VehicleCreate(BaseModel):
    registration_number: str
    vehicle_type: str
    capacity_kg: Optional[int] = None


class VehicleOut(BaseModel):
    id: int
    registration_number: str
    vehicle_type: str
    capacity_kg: Optional[int]
    is_available: bool

    class Config:
        from_attributes = True