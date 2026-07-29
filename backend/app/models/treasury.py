from datetime import datetime

from sqlalchemy import Date, DateTime, Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class TreasurySignal(Base):
    __tablename__ = "treasury_signals"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    as_of_date: Mapped[datetime] = mapped_column(Date, nullable=False)
    cash_in: Mapped[float] = mapped_column(Float, nullable=False)
    cash_out: Mapped[float] = mapped_column(Float, nullable=False)
    balance: Mapped[float] = mapped_column(Float, nullable=False)


class ForecastRun(Base):
    __tablename__ = "forecast_runs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    horizon_days: Mapped[int] = mapped_column(Integer, nullable=False)
    model_version: Mapped[str] = mapped_column(String(100), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class ForecastPoint(Base):
    __tablename__ = "forecast_points"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    run_id: Mapped[int] = mapped_column(ForeignKey("forecast_runs.id"), nullable=False)
    as_of_date: Mapped[datetime] = mapped_column(Date, nullable=False)
    predicted_balance: Mapped[float] = mapped_column(Float, nullable=False)
    lower_bound: Mapped[float] = mapped_column(Float, nullable=False)
    upper_bound: Mapped[float] = mapped_column(Float, nullable=False)


class StressScenarioRun(Base):
    __tablename__ = "stress_scenario_runs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    scenario_name: Mapped[str] = mapped_column(String(100), nullable=False)
    severity: Mapped[str] = mapped_column(String(20), nullable=False)
    shock_percent: Mapped[float] = mapped_column(Float, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class StressScenarioPoint(Base):
    __tablename__ = "stress_scenario_points"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    run_id: Mapped[int] = mapped_column(ForeignKey("stress_scenario_runs.id"), nullable=False)
    as_of_date: Mapped[datetime] = mapped_column(Date, nullable=False)
    baseline_balance: Mapped[float] = mapped_column(Float, nullable=False)
    stressed_balance: Mapped[float] = mapped_column(Float, nullable=False)


class AnomalyEvent(Base):
    __tablename__ = "anomaly_events"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    signal_id: Mapped[int] = mapped_column(ForeignKey("treasury_signals.id"), nullable=True)
    score: Mapped[float] = mapped_column(Float, nullable=False)
    severity: Mapped[str] = mapped_column(String(20), nullable=False)
    reason: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
