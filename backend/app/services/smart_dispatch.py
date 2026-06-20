from sqlalchemy.orm import Session
from app.models.driver import Driver
from app.models.vehicle import Vehicle


# -------------------------
# SMART DRIVER SELECTION
# -------------------------
def get_best_driver(db: Session):
    return (
        db.query(Driver)
        .filter(Driver.is_available == True)
        .order_by(Driver.id.asc())  # placeholder scoring system
        .first()
    )


# -------------------------
# SMART VEHICLE SELECTION
# -------------------------
def get_best_vehicle(db: Session):
    return (
        db.query(Vehicle)
        .filter(Vehicle.is_available == True)
        .order_by(Vehicle.id.asc())  # placeholder scoring system
        .first()
    )