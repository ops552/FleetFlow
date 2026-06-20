from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.vehicle import Vehicle
from app.schemas.vehicle import VehicleCreate, VehicleOut
from app.auth.dependencies import get_current_user

router = APIRouter(prefix="/vehicles", tags=["Vehicles"])


# CREATE VEHICLE
@router.post("/", response_model=VehicleOut)
def create_vehicle(
    vehicle: VehicleCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    existing = db.query(Vehicle).filter(
        Vehicle.registration_number == vehicle.registration_number
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Vehicle already exists")

    new_vehicle = Vehicle(
        registration_number=vehicle.registration_number,
        vehicle_type=vehicle.vehicle_type,
        capacity_kg=vehicle.capacity_kg
    )

    db.add(new_vehicle)
    db.commit()
    db.refresh(new_vehicle)

    return new_vehicle


# GET ALL VEHICLES
@router.get("/", response_model=list[VehicleOut])
def get_vehicles(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return db.query(Vehicle).all()


# GET SINGLE VEHICLE
@router.get("/{vehicle_id}", response_model=VehicleOut)
def get_vehicle(
    vehicle_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    vehicle = db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()

    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")

    return vehicle