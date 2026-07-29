from datetime import date, timedelta

from sqlalchemy import desc, select
from sqlalchemy.orm import Session

from app.models.treasury import (
    AnomalyEvent,
    ForecastPoint,
    ForecastRun,
    StressScenarioPoint,
    StressScenarioRun,
    TreasurySignal,
)


class TreasuryRepository:
    def __init__(self, db: Session):
        self.db = db

    def seed_signals_if_empty(self) -> None:
        existing = self.db.scalar(select(TreasurySignal.id).limit(1))
        if existing:
            return

        today = date.today()
        signals = []
        balance = 1_000_000.0
        for i in range(30):
            cash_in = 150_000 + (i * 1200)
            cash_out = 130_000 + (i * 900)
            balance += cash_in - cash_out
            signals.append(
                TreasurySignal(
                    as_of_date=today - timedelta(days=(29 - i)),
                    cash_in=cash_in,
                    cash_out=cash_out,
                    balance=balance,
                )
            )
        self.db.add_all(signals)
        self.db.commit()

    def get_recent_signals(self, limit: int = 30) -> list[TreasurySignal]:
        stmt = select(TreasurySignal).order_by(desc(TreasurySignal.as_of_date)).limit(limit)
        return list(reversed(self.db.scalars(stmt).all()))

    def save_forecast(self, horizon_days: int, model_version: str, points: list[dict]) -> None:
        run = ForecastRun(horizon_days=horizon_days, model_version=model_version)
        self.db.add(run)
        self.db.flush()

        entries = [ForecastPoint(run_id=run.id, **point) for point in points]
        self.db.add_all(entries)
        self.db.commit()

    def save_stress_run(self, scenario_name: str, severity: str, shock_percent: float, points: list[dict]) -> None:
        run = StressScenarioRun(scenario_name=scenario_name, severity=severity, shock_percent=shock_percent)
        self.db.add(run)
        self.db.flush()

        entries = [StressScenarioPoint(run_id=run.id, **point) for point in points]
        self.db.add_all(entries)
        self.db.commit()

    def save_anomalies(self, anomalies: list[dict]) -> None:
        if not anomalies:
            return
        self.db.add_all([AnomalyEvent(**anomaly) for anomaly in anomalies])
        self.db.commit()

    def list_anomalies(self, limit: int) -> list[AnomalyEvent]:
        stmt = select(AnomalyEvent).order_by(desc(AnomalyEvent.created_at)).limit(limit)
        return self.db.scalars(stmt).all()
