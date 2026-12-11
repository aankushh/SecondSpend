from fastapi import APIRouter, Request, Response, status

from app.api.v1.schemas import CheckResult, LiveResponse, ReadyChecks, ReadyResponse
from app.core.errors import request_id_of
from app.db.health import ProbeResult, check_database, check_postgis

router = APIRouter(prefix="/health", tags=["health"])


@router.get("/live", response_model=LiveResponse, summary="Liveness")
def live(request: Request) -> LiveResponse:
    """The API process is running. Does not touch the database."""
    return LiveResponse(status="ok", request_id=request_id_of(request))


def _to_result(probe: ProbeResult) -> CheckResult:
    return CheckResult(
        status="ok" if probe.ok else "unavailable", reason=probe.reason, version=probe.version
    )


@router.get(
    "/ready",
    response_model=ReadyResponse,
    summary="Readiness",
    responses={503: {"model": ReadyResponse, "description": "A dependency is unhealthy"}},
)
def ready(request: Request, response: Response) -> ReadyResponse:
    """PostgreSQL is reachable and PostGIS answers a real query."""
    engine = request.app.state.engine
    database = check_database(engine)
    # Skip the PostGIS query if the database itself is down; report why.
    postgis = check_postgis(engine) if database.ok else ProbeResult(ok=False, reason="skipped")
    healthy = database.ok and postgis.ok
    if not healthy:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return ReadyResponse(
        status="ready" if healthy else "unavailable",
        checks=ReadyChecks(database=_to_result(database), postgis=_to_result(postgis)),
        request_id=request_id_of(request),
    )
