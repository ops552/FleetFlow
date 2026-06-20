from sqlalchemy.orm import Session
from app.models.driver import Driver
from app.models.vehicle import Vehicle


def find_available_driver(db: Session):
    return db.query(Driver).filter(Driver.is_available == True).first()


def find_available_vehicle(db: Session):
    return db.query(Vehicle).filter(Vehicle.is_available == True).first()