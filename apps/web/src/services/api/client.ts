import type { ApiErrorBody } from '@/types/health'

export class ApiUnreachableError extends Error {
  constructor() {
    super('The API could not be reached.')
    this.name = 'ApiUnreachableError'
  }
}

export class ApiError extends Error {
  readonly status: number
  readonly code: string
  readonly requestId: string | null

  constructor(status: number, code: string, message: string, requestId: string | null) {
    super(message)
    this.name = 'ApiError'
    this.status = status
    this.code = code
    this.requestId = requestId
  }
}

export function apiBaseUrl(): string {
  const configured = import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000'
  return configured.replace(/\/+$/, '')
}

interface RequestOptions {
  /** Non-2xx statuses whose JSON body is a valid result (for example readiness 503). */
  acceptStatuses?: number[]
  timeoutMs?: number
}

export async function getJson<T>(path: string, options: RequestOptions = {}): Promise<T> {
  const { acceptStatuses = [], timeoutMs = 5000 } = options
  let response: Response
  try {
    response = await fetch(`${apiBaseUrl()}${path}`, {
      headers: { Accept: 'application/json' },
      signal: AbortSignal.timeout(timeoutMs),
    })
  } catch {
    throw new ApiUnreachableError()
  }

  if (response.ok || acceptStatuses.includes(response.status)) {
    return (await response.json()) as T
  }

  const body = (await response.json().catch(() => null)) as Partial<ApiErrorBody> | null
  throw new ApiError(
    response.status,
    body?.error?.code ?? 'http_error',
    body?.error?.message ?? 'The API returned an error.',
    body?.error?.request_id ?? null,
  )
}
