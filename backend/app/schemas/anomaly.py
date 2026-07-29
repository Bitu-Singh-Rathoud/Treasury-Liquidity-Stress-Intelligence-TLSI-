from datetime import datetime

from pydantic import BaseModel


class AnomalyOut(BaseModel):
    score: float
    severity: str
    reason: str
    created_at: datetime


class AnomalyResponse(BaseModel):
    items: list[AnomalyOut]
