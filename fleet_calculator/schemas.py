from pydantic import BaseModel, ConfigDict


class FleetCreate(BaseModel):
    cars: int
    fuel: float
    salary: float
    repair: float
    income: float


class FleetUpdate(BaseModel):
    cars: int | None = None
    fuel: float | None = None
    salary: float | None = None
    repair: float | None = None
    income: float | None = None


class FleetResponse(BaseModel):
    id: int
    cars: int
    fuel: float
    salary: float
    repair: float
    income: float

    model_config = ConfigDict(from_attributes=True)