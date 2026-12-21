from datetime import datetime
from typing import Annotated, Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from kpi_mcp.domain.models.kpi import ScheduleFrequency

KPIName = Annotated[str, Field(min_length=1, max_length=50)]
KPIDescription = Annotated[str, Field(min_length=1, max_length=500)]
KPIExpression = Annotated[
    dict[str, Any],
    Field(description="Structured JSON definition of the KPI aggregation or formula"),
]
UnitFormat = Annotated[str, Field(min_length=1, max_length=20)]


class KPIBase(BaseModel):
    """Base schema for KPI with common attributes."""

    name: KPIName
    description: KPIDescription | None = None
    schedule_frequency: ScheduleFrequency | None = None
    kpi_expression: KPIExpression
    unit_format: UnitFormat | None = None


class KPICreate(KPIBase):
    """Schema for creating a new KPI."""

    dataset_id: UUID


class KPIUpdate(BaseModel):
    """Schema for updating an existing KPI."""

    name: KPIName | None = None
    description: KPIDescription | None = None
    schedule_frequency: ScheduleFrequency | None = None
    kpi_expression: KPIExpression | None = None
    unit_format: UnitFormat | None = None
    is_active: bool | None = None


class KPIResponse(KPIBase):
    """Schema for representing a KPI returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    dataset_id: UUID
    is_active: bool
    created_at: datetime
    updated_at: datetime


# from pydantic import ValidationError

# KPIUpdate(unit_format="%")            # OK: only one field
# KPIUpdate(name=None)                  # OK: explicit null

# try:
#     KPIUpdate(name="")                # constraint still applies
# except ValidationError as e:
#     print(e.errors()[0]["type"])      # string_too_short

# try:
#     KPICreate(name="Sales", dataset_id="...")  # missing kpi_expression
# except ValidationError as e:
#     print(e.errors()[0]["loc"])       # ('kpi_expression',) or dataset_id error
