const API_BASE = '/api';

let accessToken = null;
let unauthorizedHandler = null;
let refreshPromise = null;

export function setAccessToken(token) {
  accessToken = token || null;
}

export function getAccessToken() {
  return accessToken;
}

export function setUnauthorizedHandler(handler) {
  unauthorizedHandler = typeof handler === 'function' ? handler : null;
}

export class ApiError extends Error {
  constructor(message, status, body) {
    super(message);
    this.name = 'ApiError';
    this.status = status;
    this.body = body;
  }
}

async function readResponse(response) {
  if (response.status === 204) return null;
  const text = await response.text();
  if (!text) return null;
  try {
    return JSON.parse(text);
  } catch {
    return text;
  }
}

function errorMessage(body, fallback) {
  if (body && typeof body === 'object') {
    if (typeof body.error === 'string') return body.error;
    if (typeof body.detail === 'string') return body.detail;
    if (typeof body.message === 'string') return body.message;
  }
  return fallback;
}

async function refreshAccessToken() {
  if (!refreshPromise) {
    refreshPromise = (async () => {
      try {
        const response = await fetch('/auth/refresh', {
          method: 'POST',
          credentials: 'include',
          headers: { Accept: 'application/json' }
        });
        const body = await readResponse(response);
        if (!response.ok || !body || typeof body.access_token !== 'string') {
          setAccessToken(null);
          return false;
        }
        setAccessToken(body.access_token);
        return true;
      } catch {
        setAccessToken(null);
        return false;
      } finally {
        refreshPromise = null;
      }
    })();
  }
  return refreshPromise;
}

async function request(path, options = {}) {
  const { auth = false, retryUnauthorized = true, ...fetchOptions } = options;
  const headers = new Headers(fetchOptions.headers || {});
  headers.set('Accept', 'application/json');
  if (fetchOptions.body && !headers.has('Content-Type')) {
    headers.set('Content-Type', 'application/json');
  }
  if (auth && accessToken) {
    headers.set('Authorization', `Bearer ${accessToken}`);
  }

  const requestUrl = path.startsWith('/auth/') ? path : `${API_BASE}${path}`;
  const response = await fetch(requestUrl, {
    ...fetchOptions,
    headers,
    credentials: 'include'
  });
  const body = await readResponse(response);

  if (response.status === 401 && auth && retryUnauthorized) {
    const refreshed = await refreshAccessToken();
    if (refreshed) {
      return request(path, { ...options, retryUnauthorized: false });
    }
    setAccessToken(null);
    if (unauthorizedHandler) unauthorizedHandler();
  }

  if (!response.ok) {
    throw new ApiError(errorMessage(body, `Request failed (${response.status})`), response.status, body);
  }
  return body;
}

function jsonBody(value) {
  return JSON.stringify(value);
}

export const signup = (payload) => request('/auth/signup', {
  method: 'POST',
  body: jsonBody(payload)
});

export const login = (payload) => request('/auth/login', {
  method: 'POST',
  body: jsonBody(payload)
});

export const refresh = () => refreshAccessToken();

export const logout = () => request('/auth/logout', {
  method: 'POST',
  auth: true
});

export const requestPasswordReset = (payload) => request('/auth/password-reset/request', {
  method: 'POST',
  body: jsonBody(payload)
});

export const confirmPasswordReset = (payload) => request('/auth/password-reset/confirm', {
  method: 'POST',
  body: jsonBody(payload)
});

export function searchCatalog({ q, preferred_unit_id, include_content = true }) {
  const params = new URLSearchParams();
  params.set('q', q);
  if (preferred_unit_id !== null && preferred_unit_id !== undefined && preferred_unit_id !== '') {
    params.set('preferred_unit_id', String(preferred_unit_id));
  }
  params.set('include_content', String(include_content));
  return request(`/search?${params.toString()}`, { method: 'GET', auth: true });
}

export const recordSearchClick = (searchId, payload) => request(`/search/${encodeURIComponent(searchId)}/clicks`, {
  method: 'POST',
  auth: true,
  body: jsonBody(payload)
});

export const getConsent = () => request('/consent', { method: 'GET', auth: true });

export const updateConsent = (payload) => request('/consent', {
  method: 'PUT',
  auth: true,
  body: jsonBody(payload)
});

export const getPreferences = () => request('/preferences', { method: 'GET', auth: true });

export const updatePreferences = (payload) => request('/preferences', {
  method: 'PUT',
  auth: true,
  body: jsonBody(payload)
});

export const getHome = () => request('/home', { method: 'GET', auth: true });

export const recordPersonalizationEvent = (payload) => request('/personalization/events', {
  method: 'POST',
  auth: true,
  body: jsonBody(payload)
});

export function getNotifications(limit = 20) {
  const params = new URLSearchParams({ limit: String(limit) });
  return request(`/notifications?${params.toString()}`, { method: 'GET', auth: true });
}

export const api = {
  signup,
  login,
  refresh,
  logout,
  requestPasswordReset,
  confirmPasswordReset,
  searchCatalog,
  recordSearchClick,
  getConsent,
  updateConsent,
  getPreferences,
  updatePreferences,
  getHome,
  recordPersonalizationEvent,
  getNotifications
};
