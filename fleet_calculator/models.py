from sqlalchemy import Column, Integer, Float
from fleet_calculator.database import Base


class Fleet(Base):
    __tablename__ = "fleets"

    id = Column(Integer, primary_key=True, index=True)
    cars = Column(Integer, nullable=False)
    fuel = Column(Float, nullable=False)
    salary = Column(Float, nullable=False)
    repair = Column(Float, nullable=False)
    income = Column(Float, nullable=False)