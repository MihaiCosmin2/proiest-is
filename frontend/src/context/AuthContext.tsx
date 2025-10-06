import React, { createContext, useContext, useState } from "react";
import { signOut } from "firebase/auth";
import { auth } from "../firebase/config";

interface AuthContextType {
  accessToken: string | null;
  setAccessToken: (token: string | null) => void;
  logout: () => Promise<void>;
  isLoggedIn: boolean;
}

const AuthContext = createContext<AuthContextType>({
  accessToken: null,
  setAccessToken: () => {},
  logout: async () => {},
  isLoggedIn: false
});

export const useAuth = () => useContext(AuthContext);

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [accessToken, setAccessToken] = useState<string | null>(null);

  const logout = async () => {
    try {
      await signOut(auth);
      setAccessToken(null);
      // optionally clear other local/session storage if used
      localStorage.removeItem("access_token");
      window.location.href = "/login"; // simple redirect
    } catch (err) {
      console.error("Logout failed:", err);
    }
  };

  return (
    <AuthContext.Provider value={{ accessToken, setAccessToken, logout, isLoggedIn: !!accessToken }}>
      {children}
    </AuthContext.Provider>
  );
};
