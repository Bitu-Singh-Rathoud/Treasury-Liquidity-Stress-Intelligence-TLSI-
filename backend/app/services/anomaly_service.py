from datetime import datetime

from app.ml.adapters import AnomalyAdapter
from app.repositories.treasury_repository import TreasuryRepository


class AnomalyService:
    def __init__(self, repository: TreasuryRepository):
        self.repository = repository
        self.adapter = AnomalyAdapter()

    def list_anomalies(self, limit: int) -> dict:
        self.repository.seed_signals_if_empty()
        signals = self.repository.get_recent_signals()

        detected = self.adapter.detect([s.balance for s in signals])
        anomalies = [
            {
                "score": score,
                "severity": severity,
                "reason": reason,
                "created_at": datetime.utcnow(),
            }
            for score, severity, reason in detected
        ]

        self.repository.save_anomalies(anomalies)
        items = self.repository.list_anomalies(limit)

        return {
            "items": [
                {
                    "score": row.score,
                    "severity": row.severity,
                    "reason": row.reason,
                    "created_at": row.created_at,
                }
                for row in items
            ]
        }
