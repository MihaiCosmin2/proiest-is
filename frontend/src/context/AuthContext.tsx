import React, { createContext, useState, useEffect, useContext } from "react";

interface AuthContextType {
  accessToken: string | null;
  setAccessToken: (token: string | null) => void;
  logout: () => void;
  isLoggedIn: boolean;
  authFetch: (input: RequestInfo, init?: RequestInit) => Promise<Response>;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [accessToken, setAccessTokenState] = useState<string | null>(null);
  const isLoggedIn = !!accessToken;

  // wrapper so we always persist to localStorage
  const setAccessToken = (token: string | null) => {
    setAccessTokenState(token);
    if (token) {
      localStorage.setItem("access_token", token);
    } else {
      localStorage.removeItem("access_token");
    }
  };

  const logout = () => {
    setAccessToken(null);
    // later: call backend /logout to clear cookie
  };

  const refreshToken = async (): Promise<string | null> => {
    try {
      const res = await fetch("/api/refresh", {
        method: "POST",
        credentials: "include", // 🔑 send cookies
      });
      if (res.ok) {
        const data = await res.json();
        setAccessToken(data.access_token);
        return data.access_token;
      } else {
        logout();
        return null;
      }
    } catch (err) {
      console.error("Refresh failed:", err);
      logout();
      return null;
    }
  };

  // Refresh token on app load
  useEffect(() => {
    const saved = localStorage.getItem("access_token");
    if (saved) {
      setAccessToken(saved);
    }
    else if (document.cookie.includes("refresh_token")) {
        refreshToken();
    }

    // proactive refresh every 10 minutes
    const interval = setInterval(() => {
      refreshToken();
    }, 10 * 60 * 1000);

    return () => clearInterval(interval);
  }, []);

  // 🔑 fetch wrapper with automatic retry after 401
  const authFetch = async (input: RequestInfo, init?: RequestInit) => {
    const headers = new Headers(init?.headers || {});
    if (accessToken) {
      headers.set("Authorization", `Bearer ${accessToken}`);
    }

    const res = await fetch(input, { ...init, headers });

    if (res.status === 401) {
      // try refreshing once
      const refreshed = await refreshToken();
      if (refreshed) {
        headers.set("Authorization", `Bearer ${refreshed}`);
        return fetch(input, { ...init, headers });
      } else {
        logout();
      }
    }

    return res;
  };

  return (
    <AuthContext.Provider value={{ accessToken, setAccessToken, logout, isLoggedIn, authFetch }}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error("useAuth must be used inside AuthProvider");
  return ctx;
};
