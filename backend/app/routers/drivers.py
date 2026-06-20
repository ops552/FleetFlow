from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.driver import Driver
from app.schemas.driver import DriverCreate, DriverOut
from app.auth.dependencies import get_current_user

router = APIRouter(prefix="/drivers", tags=["Drivers"])


# CREATE DRIVER
@router.post("/", response_model=DriverOut)
def create_driver(
    driver: DriverCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    existing = db.query(Driver).filter(
        Driver.license_number == driver.license_number
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Driver already exists")

    new_driver = Driver(
        name=driver.name,
        license_number=driver.license_number,
        phone=driver.phone
    )

    db.add(new_driver)
    db.commit()
    db.refresh(new_driver)

    return new_driver


# GET ALL DRIVERS
@router.get("/", response_model=list[DriverOut])
def get_drivers(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return db.query(Driver).all()


# GET SINGLE DRIVER
@router.get("/{driver_id}", response_model=DriverOut)
def get_driver(
    driver_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    driver = db.query(Driver).filter(Driver.id == driver_id).first()

    if not driver:
        raise HTTPException(status_code=404, detail="Driver not found")

    return driver