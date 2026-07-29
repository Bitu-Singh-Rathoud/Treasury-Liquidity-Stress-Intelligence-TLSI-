from dataclasses import dataclass
from datetime import date


@dataclass
class ForecastInputPoint:
    as_of_date: date
    balance: float


@dataclass
class ForecastOutputPoint:
    as_of_date: date
    predicted_balance: float
    lower_bound: float
    upper_bound: float
