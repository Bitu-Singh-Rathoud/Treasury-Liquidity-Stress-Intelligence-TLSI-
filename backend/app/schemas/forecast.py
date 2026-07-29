from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class ForecastPointOut(BaseModel):
    as_of_date: date
    predicted_balance: float
    lower_bound: float
    upper_bound: float


class ForecastResponse(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    model_version: str
    horizon_days: int = Field(ge=1, le=60)
    points: list[ForecastPointOut]
