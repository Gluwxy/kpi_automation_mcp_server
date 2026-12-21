from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from kpi_mcp.domain.errors import ConflictError, DomainError, NotFoundError

HTTP_STATUS_MAP: dict[type[DomainError], int] = {
    NotFoundError: status.HTTP_404_NOT_FOUND,
    ConflictError: status.HTTP_409_CONFLICT,
}


def register_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(DomainError)
    async def handle_domain_error(_: Request, exc: DomainError) -> JSONResponse:
        code = next(
            (c for cls, c in HTTP_STATUS_MAP.items() if isinstance(exc, cls)),
            status.HTTP_400_BAD_REQUEST,
        )
        return JSONResponse(status_code=code, content={"detail": exc.message})
