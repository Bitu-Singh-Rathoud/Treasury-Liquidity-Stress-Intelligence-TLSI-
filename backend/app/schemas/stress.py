from datetime import date

from pydantic import BaseModel, Field


class StressRequest(BaseModel):
    scenario_name: str = Field(min_length=3, max_length=100)
    severity: str = Field(pattern="^(low|medium|high)$")
    shock_percent: float = Field(gt=0, le=100)


class StressPointOut(BaseModel):
    as_of_date: date
    baseline_balance: float
    stressed_balance: float


class StressResponse(BaseModel):
    scenario_name: str
    severity: str
    shock_percent: float
    points: list[StressPointOut]
