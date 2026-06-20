from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

from app.core.database import get_db
from app.models.trip import Trip
from app.models.driver import Driver
from app.models.vehicle import Vehicle
from app.schemas.trip import TripCreate, TripOut
from app.auth.dependencies import get_current_user
from app.services.dispatch import find_available_driver, find_available_vehicle

router = APIRouter(prefix="/trips", tags=["Trips"])


# -------------------------
# CREATE TRIP
# -------------------------
@router.post("/", response_model=TripOut)
def create_trip(
    trip: TripCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    driver = find_available_driver(db)
    vehicle = find_available_vehicle(db)

    if not driver:
        raise HTTPException(status_code=400, detail="No available drivers")

    if not vehicle:
        raise HTTPException(status_code=400, detail="No available vehicles")

    new_trip = Trip(
        driver_id=driver.id,
        vehicle_id=vehicle.id,
        origin=trip.origin,
        destination=trip.destination,
        status="pending"
    )

    # ❗ IMPORTANT:
    # DO NOT lock driver/vehicle here
    # They only become "busy" when trip starts (in_transit)

    db.add(new_trip)
    db.commit()
    db.refresh(new_trip)

    return new_trip

# -------------------------
# GET ALL TRIPS
# -------------------------
@router.get("/", response_model=list[TripOut])
def get_trips(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return db.query(Trip).all()


# -------------------------
# UPDATE TRIP STATUS (CORE LOGIC)
# -------------------------
@router.patch("/{trip_id}/status")
def update_trip_status(
    trip_id: int,
    status: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    trip = db.query(Trip).filter(Trip.id == trip_id).first()

    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")

    if status not in ["pending", "in_transit", "delivered", "cancelled"]:
        raise HTTPException(status_code=400, detail="Invalid status")

    driver = db.query(Driver).filter(Driver.id == trip.driver_id).first()
    vehicle = db.query(Vehicle).filter(Vehicle.id == trip.vehicle_id).first()

    trip.status = status

    # -------------------------
    # STATUS LOGIC
    # -------------------------

    if status == "in_transit":
        trip.started_at = datetime.utcnow()

        driver.is_available = False
        vehicle.is_available = False

    elif status == "delivered":
        trip.completed_at = datetime.utcnow()

        driver.is_available = True
        vehicle.is_available = True

    elif status == "cancelled":
        driver.is_available = True
        vehicle.is_available = True

    db.commit()
    db.refresh(trip)

    return trip


# -------------------------
# GET SINGLE TRIP
# -------------------------
@router.get("/{trip_id}", response_model=TripOut)
def get_trip(
    trip_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    trip = db.query(Trip).filter(Trip.id == trip_id).first()

    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")

    return trip