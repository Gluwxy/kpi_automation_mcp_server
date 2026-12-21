# from typing import Any
# from uuid import UUID

# from httpx import AsyncClient

# from kpi_mcp.domain.models.dataset import Dataset
# from kpi_mcp.domain.models.kpi import ScheduleFrequency


# def _build_kpi_payload(
#     *,
#     name: str = "yield",
#     dataset_id: UUID,
#     description: str | None = "Crop yield per hectare",
#     schedule_frequency: ScheduleFrequency | None = None,
#     kpi_expression: dict[str, Any] = None,
#     unit_format: str | None = "t/Ha",
#     is_active: bool | None = True,
# ) -> dict[str, Any]:
#     return {
#         "name": name,
#         "dataset_id": str(dataset_id),
#         "description": description,
#         "schedule_frequency": (
#             schedule_frequency.value if schedule_frequency else None
#         ),
#         "kpi_expression": (
#             kpi_expression
#             if kpi_expression is not None
#             else {"aggregation": "avg", "field": "yield_ton_hectare"}
#         ),
#         "unit_format": unit_format,
#     }


# async def test_create_kpi(client: AsyncClient, dataset: Dataset):
#     payload = _build_kpi_payload(dataset_id=dataset.id)
#     response = await client.post("/kpis/", json=payload)
#     assert response.status_code == 201


# # async def test_duplicate_raises():
# #     service = KPIService(repository=FakeRepository(existing=KPI(name="yield", target=8.5)), session=None)
# #     with pytest.raises(KPIAlreadyExistsError):
# #         await service.create(KPICreate(name="yield", target=8.5))
