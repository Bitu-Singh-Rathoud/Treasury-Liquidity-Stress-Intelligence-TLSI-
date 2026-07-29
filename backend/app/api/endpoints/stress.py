from fastapi import APIRouter, Depends

from app.core.security import RoleLevel, role_required
from app.dependencies import get_repository
from app.repositories.treasury_repository import TreasuryRepository
from app.schemas.stress import StressRequest, StressResponse
from app.services.stress_service import StressService

router = APIRouter()


@router.post("/simulate", response_model=StressResponse)
def simulate_stress(
    payload: StressRequest,
    _: str = role_required(RoleLevel.admin),
    repository: TreasuryRepository = Depends(get_repository),
):
    service = StressService(repository)
    return service.simulate(
        scenario_name=payload.scenario_name,
        severity=payload.severity,
        shock_percent=payload.shock_percent,
    )
