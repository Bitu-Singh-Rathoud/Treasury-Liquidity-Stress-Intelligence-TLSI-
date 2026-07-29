from fastapi import APIRouter

from app.api.endpoints import anomaly, forecast, health, stress

router = APIRouter()
router.include_router(health.router, tags=["health"])
router.include_router(forecast.router, prefix="/forecast", tags=["forecast"])
router.include_router(stress.router, prefix="/stress", tags=["stress"])
router.include_router(anomaly.router, prefix="/anomalies", tags=["anomalies"])
