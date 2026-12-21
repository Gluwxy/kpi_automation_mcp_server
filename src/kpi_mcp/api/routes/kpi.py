from fastapi import APIRouter, HTTPException

from kpi_mcp.api.deps import KPIServiceDependency
from kpi_mcp.domain.schemas.kpi import KPICreate, KPIResponse
from kpi_mcp.services.kpi import KPIAlreadyExistsError

router = APIRouter(prefix="/kpis", tags=["KPIs"])

@router.post("/", response_model=KPIResponse, status_code=201)
async def create_kpi(data: KPICreate, service: KPIServiceDependency):
    """Endpoint to create a new KPI."""
    try:
        kpi = await service.create(data)
        return kpi
    except KPIAlreadyExistsError as e:
        raise HTTPException(status_code=409, detail=str(e))
