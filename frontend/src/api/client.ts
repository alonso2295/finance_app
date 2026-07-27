const API_URL = import.meta.env.VITE_API_URL as string

export class ApiError extends Error {
  status: number

  constructor(status: number, message: string) {
    super(message)
    this.status = status
  }
}

const VALIDATION_MESSAGE_TRANSLATIONS: Array<[RegExp, (match: RegExpMatchArray) => string]> = [
  [/String should have at least (\d+) character/, (m) => `Debe tener al menos ${m[1]} caracteres.`],
  [/String should have at most (\d+) character/, (m) => `Debe tener como máximo ${m[1]} caracteres.`],
  [/Input should be greater than (\S+)/, (m) => `Debe ser mayor que ${m[1]}.`],
  [/Input should be greater than or equal to (\S+)/, (m) => `Debe ser mayor o igual a ${m[1]}.`],
  [/Input should be less than or equal to (\S+)/, (m) => `Debe ser menor o igual a ${m[1]}.`],
  [/value is not a valid email address.*/, () => 'El email no tiene un formato válido.'],
  [/Field required/, () => 'Este campo es obligatorio.'],
  [/Input should be a valid (?:UUID|integer|number|date)/, () => 'El valor ingresado no es válido.'],
]

export function translateValidationMessage(message: string): string {
  for (const [pattern, translate] of VALIDATION_MESSAGE_TRANSLATIONS) {
    const match = message.match(pattern)
    if (match) return translate(match)
  }
  return message
}

async function request<T>(path: string, options: RequestInit = {}): Promise<T> {
  let response: Response
  try {
    response = await fetch(`${API_URL}${path}`, {
      ...options,
      credentials: 'include',
      headers: {
        ...(options.body ? { 'Content-Type': 'application/json' } : {}),
        ...options.headers,
      },
    })
  } catch {
    throw new ApiError(0, 'Revise su conexión e intente nuevamente.')
  }

  if (!response.ok) {
    let message = 'No fue posible completar la solicitud.'
    try {
      const data = await response.json()
      if (typeof data.detail === 'string') {
        message = data.detail
      } else if (Array.isArray(data.detail)) {
        message = data.detail
          .map((item: { msg?: string }) => (item.msg ? translateValidationMessage(item.msg) : null))
          .filter(Boolean)
          .join(' ')
      }
    } catch {
      // ignore body parse errors
    }
    throw new ApiError(response.status, message)
  }

  if (response.status === 204) {
    return undefined as T
  }

  return (await response.json()) as T
}

export const apiClient = {
  get: <T>(path: string) => request<T>(path, { method: 'GET' }),
  post: <T>(path: string, body?: unknown) =>
    request<T>(path, { method: 'POST', body: body ? JSON.stringify(body) : undefined }),
  put: <T>(path: string, body?: unknown) =>
    request<T>(path, { method: 'PUT', body: body ? JSON.stringify(body) : undefined }),
  delete: <T>(path: string) => request<T>(path, { method: 'DELETE' }),
}
