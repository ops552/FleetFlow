from pydantic import BaseModel
from typing import Optional


class TripCreate(BaseModel):
    origin: str
    destination: str


class TripOut(BaseModel):
    id: int
    driver_id: int
    vehicle_id: int
    origin: str
    destination: str
    status: str

    class Config:
        from_attributes = True