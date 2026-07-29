from app.ml.adapters import FeatureSchemaValidator, ForecastAdapter
from app.ml.base import ForecastInputPoint
from app.ml.registry import ModelRegistry
from app.repositories.treasury_repository import TreasuryRepository


class ForecastService:
    def __init__(self, repository: TreasuryRepository):
        self.repository = repository
        self.registry = ModelRegistry()
        self.validator = FeatureSchemaValidator()
        self.adapter = ForecastAdapter()

    def get_forecast(self, horizon_days: int) -> dict:
        self.repository.seed_signals_if_empty()
        signals = self.repository.get_recent_signals()

        payload = [{"as_of_date": s.as_of_date, "balance": s.balance} for s in signals]
        self.validator.validate(payload)

        model_input = [ForecastInputPoint(**item) for item in payload]
        output = self.adapter.predict(model_input, horizon_days)
        model_version = self.registry.resolve_version("forecast")

        output_data = [
            {
                "as_of_date": point.as_of_date,
                "predicted_balance": point.predicted_balance,
                "lower_bound": point.lower_bound,
                "upper_bound": point.upper_bound,
            }
            for point in output
        ]
        self.repository.save_forecast(horizon_days=horizon_days, model_version=model_version, points=output_data)

        return {
            "model_version": model_version,
            "horizon_days": horizon_days,
            "points": output_data,
        }
