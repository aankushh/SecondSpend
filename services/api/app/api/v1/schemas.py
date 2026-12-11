from typing import Literal

from pydantic import BaseModel


class LiveResponse(BaseModel):
    status: Literal["ok"]
    request_id: str | None = None


class CheckResult(BaseModel):
    status: Literal["ok", "unavailable"]
    reason: str | None = None
    version: str | None = None


class ReadyChecks(BaseModel):
    database: CheckResult
    postgis: CheckResult


class ReadyResponse(BaseModel):
    status: Literal["ready", "unavailable"]
    checks: ReadyChecks
    request_id: str | None = None
