export interface LiveResponse {
  status: 'ok'
  request_id: string | null
}

export interface CheckResult {
  status: 'ok' | 'unavailable'
  reason: string | null
  version: string | null
}

export interface ReadyResponse {
  status: 'ready' | 'unavailable'
  checks: { database: CheckResult; postgis: CheckResult }
  request_id: string | null
}

export interface ApiErrorBody {
  error: { code: string; message: string; details: unknown[]; request_id: string | null }
}
