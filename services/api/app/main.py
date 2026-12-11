from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.core.config import Settings, get_settings
from app.core.errors import register_error_handlers
from app.core.logging import setup_logging
from app.core.request_id import HEADER, RequestIDMiddleware
from app.db.session import create_db_engine

API_PREFIX = "/api/v1"


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or get_settings()
    setup_logging(settings)

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        # Engine creation does not connect; the API starts even if PostgreSQL is down.
        app.state.engine = create_db_engine(settings)
        try:
            yield
        finally:
            app.state.engine.dispose()

    app = FastAPI(
        title="The Second Spend API",
        version="0.1.0",
        description=(
            "Application foundation (TSS-003). Only health endpoints exist; "
            "domain endpoints are not implemented yet."
        ),
        docs_url=f"{API_PREFIX}/docs",
        redoc_url=f"{API_PREFIX}/redoc",
        openapi_url=f"{API_PREFIX}/openapi.json",
        lifespan=lifespan,
    )
    app.state.settings = settings

    # Order: the last added middleware runs first (outermost). Request ID wraps everything.
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.api_cors_origins,
        allow_credentials=False,
        allow_methods=["GET", "OPTIONS"],
        allow_headers=[HEADER, "Content-Type"],
        expose_headers=[HEADER],
    )
    app.add_middleware(RequestIDMiddleware)

    register_error_handlers(app, diagnostics=settings.log_diagnostics)
    app.include_router(api_router, prefix=API_PREFIX)
    return app


app = create_app()
