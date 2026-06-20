from pydantic import BaseModel
from typing import Optional


class DriverCreate(BaseModel):
    name: str
    license_number: str
    phone: Optional[str] = None


class DriverOut(BaseModel):
    id: int
    name: str
    license_number: str
    phone: Optional[str]
    is_available: bool

    class Config:
        from_attributes = True