from app.ml.adapters import ForecastAdapter, StressAdapter
from app.ml.base import ForecastInputPoint
from app.repositories.treasury_repository import TreasuryRepository


class StressService:
    def __init__(self, repository: TreasuryRepository):
        self.repository = repository
        self.forecast_adapter = ForecastAdapter()
        self.stress_adapter = StressAdapter()

    def simulate(self, scenario_name: str, severity: str, shock_percent: float, horizon_days: int = 7) -> dict:
        self.repository.seed_signals_if_empty()
        signals = self.repository.get_recent_signals()
        baseline_input = [ForecastInputPoint(as_of_date=s.as_of_date, balance=s.balance) for s in signals]

        baseline = self.forecast_adapter.predict(baseline_input, horizon_days)
        stressed = self.stress_adapter.simulate(baseline, shock_percent)

        points = [
            {
                "as_of_date": base.as_of_date,
                "baseline_balance": base.predicted_balance,
                "stressed_balance": stress.upper_bound,
            }
            for base, stress in zip(baseline, stressed, strict=True)
        ]

        self.repository.save_stress_run(scenario_name, severity, shock_percent, points)

        return {
            "scenario_name": scenario_name,
            "severity": severity,
            "shock_percent": shock_percent,
            "points": points,
        }
