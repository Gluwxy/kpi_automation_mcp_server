from collections.abc import AsyncGenerator
from contextlib import AsyncExitStack, asynccontextmanager

import uvicorn
from fastapi import FastAPI
from fastapi.responses import JSONResponse

from kpi_mcp.api.routes import kpi
from kpi_mcp.core.config import get_settings
from kpi_mcp.core.db import dispose_async_engine
from kpi_mcp.mcp.server import mcp


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncGenerator[None]:
    async with AsyncExitStack() as stack:
        stack.push_async_callback(dispose_async_engine)
        await stack.enter_async_context(mcp.session_manager.run())
        yield


app = FastAPI(lifespan=lifespan)


@app.get("/health")
async def health() -> JSONResponse:
    return JSONResponse({"status": "healthy"})


app.include_router(router=kpi.router)
# Keep this mount last: "/" catches every path not matched above.
app.mount("/", mcp.streamable_http_app())


def main() -> None:
    settings = get_settings()
    uvicorn.run(app, host=settings.mcp_host, port=settings.mcp_port)


if __name__ == "__main__":
    main()
