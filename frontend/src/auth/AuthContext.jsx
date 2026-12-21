import { createContext, useCallback, useContext, useEffect, useMemo, useState } from 'react';
import { logout as apiLogout, refresh, setAccessToken, setUnauthorizedHandler } from '../services/api.js';

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  const acceptAuthentication = useCallback((response) => {
    if (!response || typeof response.access_token !== 'string') return;
    setAccessToken(response.access_token);
    setUser(response.user ?? null);
    setLoading(false);
  }, []);

  const clearAuthentication = useCallback(() => {
    setAccessToken(null);
    setUser(null);
    setLoading(false);
  }, []);

  useEffect(() => {
    let active = true;
    setUnauthorizedHandler(() => {
      if (active) {
        setUser(null);
        setLoading(false);
      }
    });

    refresh()
      .then((refreshed) => {
        if (active && !refreshed) {
          setUser(null);
        }
      })
      .catch(() => {
        if (active) setUser(null);
      })
      .finally(() => {
        if (active) setLoading(false);
      });

    return () => {
      active = false;
      setUnauthorizedHandler(null);
    };
  }, []);

  const signOut = useCallback(async () => {
    try {
      await apiLogout();
    } finally {
      clearAuthentication();
    }
  }, [clearAuthentication]);

  const value = useMemo(() => ({
    user,
    isAuthenticated: Boolean(user) || Boolean(user === null && !loading && false),
    loading,
    acceptAuthentication,
    clearAuthentication,
    signOut
  }), [user, loading, acceptAuthentication, clearAuthentication, signOut]);

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider.');
  }
  return context;
}
