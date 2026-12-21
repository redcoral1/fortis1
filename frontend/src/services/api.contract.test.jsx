import { afterEach, describe, expect, it, vi } from 'vitest';
import { confirmPasswordReset, login, refresh, requestPasswordReset, setAccessToken, signup } from './api.js';

function jsonResponse(body, status = 200) {
  return {
    ok: status >= 200 && status < 300,
    status,
    text: async () => JSON.stringify(body)
  };
}

afterEach(async () => {
  setAccessToken(null);
  vi.restoreAllMocks();
});

describe('authentication API contract paths', () => {
  it('sends signup and login requests to the contracted auth routes', async () => {
    const fetchSpy = vi.spyOn(globalThis, 'fetch')
      .mockResolvedValueOnce(jsonResponse({ access_token: 'signup-token' }, 201))
      .mockResolvedValueOnce(jsonResponse({ access_token: 'login-token' }));

    await signup({ email: 'patient@example.com', password: 'long-password-123' });
    await login({ email: 'patient@example.com', password: 'long-password-123' });

    expect(fetchSpy.mock.calls[0][0]).toBe('/auth/signup');
    expect(fetchSpy.mock.calls[0][1].method).toBe('POST');
    expect(JSON.parse(fetchSpy.mock.calls[0][1].body)).toEqual({ email: 'patient@example.com', password: 'long-password-123' });
    expect(fetchSpy.mock.calls[1][0]).toBe('/auth/login');
    expect(fetchSpy.mock.calls[1][1].method).toBe('POST');
  });

  it('sends refresh and password-reset requests to their contracted auth routes', async () => {
    const fetchSpy = vi.spyOn(globalThis, 'fetch')
      .mockResolvedValueOnce(jsonResponse({ access_token: 'refreshed-token' }))
      .mockResolvedValueOnce(jsonResponse({ message: 'Request received', delivery_available: false }, 202))
      .mockResolvedValueOnce(jsonResponse({ message: 'Password updated' }));

    await expect(refresh()).resolves.toBe(true);
    await requestPasswordReset({ email: 'patient@example.com' });
    await confirmPasswordReset({ token: 'a'.repeat(32), new_password: 'new-long-password-123' });

    expect(fetchSpy.mock.calls[0][0]).toBe('/auth/refresh');
    expect(fetchSpy.mock.calls[0][1].credentials).toBe('include');
    expect(fetchSpy.mock.calls[1][0]).toBe('/auth/password-reset/request');
    expect(fetchSpy.mock.calls[2][0]).toBe('/auth/password-reset/confirm');
    expect(fetchSpy.mock.calls[2][1].method).toBe('POST');
  });
});
