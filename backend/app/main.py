from fastapi import FastAPI

from app.routers import auth, drivers, vehicles, trips
from app.routers import dashboard

app = FastAPI(
    title="FleetFlow API",
    version="1.0.0"
)

# -------------------------
# ROUTERS
# -------------------------
app.include_router(auth.router)
app.include_router(drivers.router)
app.include_router(vehicles.router)
app.include_router(trips.router)
app.include_router(dashboard.router)


# -------------------------
# HEALTH CHECK
# -------------------------
@app.get("/")
def root():
    return {
        "message": "FleetFlow API is running"
    }