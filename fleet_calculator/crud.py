from sqlalchemy.orm import Session
from fleet_calculator import models, schemas


def create_fleet(db: Session, fleet: schemas.FleetCreate):
    db_fleet = models.Fleet(**fleet.model_dump())
    db.add(db_fleet)
    db.commit()
    db.refresh(db_fleet)
    return db_fleet


def get_fleets(db: Session):
    return db.query(models.Fleet).all()


def get_fleet(db: Session, fleet_id: int):
    return db.query(models.Fleet).filter(
        models.Fleet.id == fleet_id
    ).first()


def update_fleet(db: Session, fleet_id: int, fleet: schemas.FleetUpdate):
    db_fleet = get_fleet(db, fleet_id)

    if db_fleet is None:
        return None

    for key, value in fleet.model_dump(exclude_unset=True).items():
        setattr(db_fleet, key, value)

    db.commit()
    db.refresh(db_fleet)
    return db_fleet


def delete_fleet(db: Session, fleet_id: int):
    db_fleet = get_fleet(db, fleet_id)

    if db_fleet is None:
        return False

    db.delete(db_fleet)
    db.commit()
    return True