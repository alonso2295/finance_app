import { afterEach, describe, expect, it, vi } from 'vitest'
import { apiClient, ApiError, translateValidationMessage } from './client'

describe('translateValidationMessage', () => {
  it('translates minimum length errors', () => {
    expect(translateValidationMessage('String should have at least 8 characters')).toBe(
      'Debe tener al menos 8 caracteres.',
    )
  })

  it('translates "greater than" errors', () => {
    expect(translateValidationMessage('Input should be greater than 0')).toBe('Debe ser mayor que 0.')
  })

  it('falls back to the original message when no rule matches', () => {
    expect(translateValidationMessage('Some unknown error')).toBe('Some unknown error')
  })
})

describe('apiClient error handling', () => {
  afterEach(() => {
    vi.unstubAllGlobals()
  })

  it('raises a friendly ApiError when the network request fails', async () => {
    vi.stubGlobal('fetch', vi.fn().mockRejectedValue(new TypeError('Failed to fetch')))

    await expect(apiClient.get('/categories')).rejects.toMatchObject({
      message: 'Revise su conexión e intente nuevamente.',
      status: 0,
    })
  })

  it('joins and translates FastAPI validation error arrays', async () => {
    vi.stubGlobal(
      'fetch',
      vi.fn().mockResolvedValue(
        new Response(
          JSON.stringify({
            detail: [{ msg: 'String should have at least 3 characters' }],
          }),
          { status: 422 },
        ),
      ),
    )

    await expect(apiClient.post('/auth/signup', {})).rejects.toMatchObject({
      message: 'Debe tener al menos 3 caracteres.',
      status: 422,
    })
  })

  it('resolves with parsed JSON on success', async () => {
    vi.stubGlobal(
      'fetch',
      vi.fn().mockResolvedValue(new Response(JSON.stringify({ ok: true }), { status: 200 })),
    )

    await expect(apiClient.get('/health')).resolves.toEqual({ ok: true })
  })

  it('is an instance of ApiError', async () => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response('{}', { status: 404 })))

    try {
      await apiClient.get('/missing')
      expect.unreachable()
    } catch (err) {
      expect(err).toBeInstanceOf(ApiError)
    }
  })
})
