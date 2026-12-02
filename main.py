from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from fleet_calculator.database import Base, engine, get_db
from fleet_calculator import crud, schemas

app = FastAPI(
    title="Fleet Calculator API",
    description="API for Fleet Management and Calculation",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "message": "Welcome to Fleet Calculator API"
    }


@app.post("/fleets/", response_model=schemas.FleetResponse)
def create_fleet(
    fleet: schemas.FleetCreate,
    db: Session = Depends(get_db)
):
    return crud.create_fleet(db, fleet)


@app.get("/fleets/")
def read_fleets(db: Session = Depends(get_db)):
    return crud.get_fleets(db)


@app.get("/fleets/{fleet_id}", response_model=schemas.FleetResponse)
def read_fleet(
    fleet_id: int,
    db: Session = Depends(get_db)
):
    fleet = crud.get_fleet(db, fleet_id)

    if fleet is None:
        raise HTTPException(status_code=404, detail="Fleet not found")

    return fleet


@app.put("/fleets/{fleet_id}", response_model=schemas.FleetResponse)
def update_fleet(
    fleet_id: int,
    fleet: schemas.FleetUpdate,
    db: Session = Depends(get_db)
):
    updated = crud.update_fleet(db, fleet_id, fleet)

    if updated is None:
        raise HTTPException(status_code=404, detail="Fleet not found")

    return updated


@app.delete("/fleets/{fleet_id}")
def remove_fleet(
    fleet_id: int,
    db: Session = Depends(get_db)
):
    deleted = crud.delete_fleet(db, fleet_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Fleet not found")

    return {"message": "Fleet deleted successfully"}


@app.get("/calculate/{fleet_id}")
def calculate_fleet(
    fleet_id: int,
    db: Session = Depends(get_db)
):
    fleet = crud.get_fleet(db, fleet_id)

    if fleet is None:
        raise HTTPException(status_code=404, detail="Fleet not found")

    expenses = fleet.fuel + fleet.salary + fleet.repair
    profit = fleet.income - expenses

    return {
        "cars": fleet.cars,
        "income": fleet.income,
        "total_expenses": expenses,
        "profit": profit
    }