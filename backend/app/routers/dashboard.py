from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.driver import Driver
from app.models.vehicle import Vehicle
from app.models.trip import Trip
from app.auth.dependencies import get_current_user

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


# -------------------------
# FLEET OVERVIEW
# -------------------------
@router.get("/overview")
def fleet_overview(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    total_drivers = db.query(Driver).count()
    available_drivers = db.query(Driver).filter(Driver.is_available == True).count()

    total_vehicles = db.query(Vehicle).count()
    available_vehicles = db.query(Vehicle).filter(Vehicle.is_available == True).count()

    active_trips = db.query(Trip).filter(Trip.status == "in_transit").count()
    pending_trips = db.query(Trip).filter(Trip.status == "pending").count()

    return {
        "drivers": {
            "total": total_drivers,
            "available": available_drivers,
            "busy": total_drivers - available_drivers
        },
        "vehicles": {
            "total": total_vehicles,
            "available": available_vehicles,
            "busy": total_vehicles - available_vehicles
        },
        "trips": {
            "active": active_trips,
            "pending": pending_trips
        }
    }


# -------------------------
# LIVE DISPATCH BOARD
# -------------------------
@router.get("/active-trips")
def active_trips(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    return db.query(Trip).filter(Trip.status == "in_transit").all()


# -------------------------
# AVAILABLE RESOURCES
# -------------------------
@router.get("/available")
def available_resources(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    return {
        "drivers": db.query(Driver).filter(Driver.is_available == True).all(),
        "vehicles": db.query(Vehicle).filter(Vehicle.is_available == True).all()
    }