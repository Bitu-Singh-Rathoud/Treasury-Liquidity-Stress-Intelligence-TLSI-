from fastapi import APIRouter, Depends, Query

from app.core.security import RoleLevel, role_required
from app.dependencies import get_repository
from app.repositories.treasury_repository import TreasuryRepository
from app.schemas.anomaly import AnomalyResponse
from app.services.anomaly_service import AnomalyService

router = APIRouter()


@router.get("", response_model=AnomalyResponse)
def list_anomalies(
    limit: int = Query(default=10, ge=1, le=100),
    _: str = role_required(RoleLevel.analyst),
    repository: TreasuryRepository = Depends(get_repository),
):
    service = AnomalyService(repository)
    return service.list_anomalies(limit)
