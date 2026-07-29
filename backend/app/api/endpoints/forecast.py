from fastapi import APIRouter, Depends, Query

from app.core.security import RoleLevel, role_required
from app.dependencies import get_repository
from app.repositories.treasury_repository import TreasuryRepository
from app.schemas.forecast import ForecastResponse
from app.services.forecast_service import ForecastService

router = APIRouter()


@router.get("", response_model=ForecastResponse)
def get_forecast(
    horizon_days: int = Query(default=7, ge=1, le=60),
    _: str = role_required(RoleLevel.analyst),
    repository: TreasuryRepository = Depends(get_repository),
):
    service = ForecastService(repository)
    return service.get_forecast(horizon_days)
