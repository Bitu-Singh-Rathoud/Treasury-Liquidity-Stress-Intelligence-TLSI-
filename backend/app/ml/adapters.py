from datetime import timedelta

from app.ml.base import ForecastInputPoint, ForecastOutputPoint


class FeatureSchemaValidator:
    required_keys = {"as_of_date", "balance"}

    def validate(self, payload: list[dict]) -> None:
        for item in payload:
            if not self.required_keys.issubset(item.keys()):
                raise ValueError("Feature schema mismatch")


class ForecastAdapter:
    def predict(self, points: list[ForecastInputPoint], horizon_days: int) -> list[ForecastOutputPoint]:
        if not points:
            return []

        base = points[-1].balance
        drift = (points[-1].balance - points[0].balance) / max(1, len(points) - 1)
        output: list[ForecastOutputPoint] = []

        for day in range(1, horizon_days + 1):
            value = base + drift * day
            output.append(
                ForecastOutputPoint(
                    as_of_date=points[-1].as_of_date + timedelta(days=day),
                    predicted_balance=round(value, 2),
                    lower_bound=round(value * 0.95, 2),
                    upper_bound=round(value * 1.05, 2),
                )
            )
        return output


class StressAdapter:
    def simulate(self, baseline: list[ForecastOutputPoint], shock_percent: float) -> list[ForecastOutputPoint]:
        multiplier = 1 - (shock_percent / 100)
        return [
            ForecastOutputPoint(
                as_of_date=point.as_of_date,
                predicted_balance=point.predicted_balance,
                lower_bound=point.lower_bound,
                upper_bound=round(point.predicted_balance * multiplier, 2),
            )
            for point in baseline
        ]


class AnomalyAdapter:
    def detect(self, balances: list[float]) -> list[tuple[float, str, str]]:
        if not balances:
            return []

        mean = sum(balances) / len(balances)
        spread = max(1.0, (max(balances) - min(balances)) / 2)
        anomalies = []

        for value in balances:
            score = abs(value - mean) / spread
            if score >= 1:
                severity = "high" if score >= 1.5 else "medium"
                anomalies.append((round(score, 3), severity, "Liquidity deviation from expected range"))

        return anomalies
