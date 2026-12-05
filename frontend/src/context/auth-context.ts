import { createContext } from 'react';
import { UserProfile } from '../api/auth';

export interface AuthContextValue {
  user: UserProfile | null;
  isAuthenticated: boolean;
  setSession: (user: UserProfile, access: string, refresh: string) => void;
  clearSession: () => void;
}

export const AuthContext = createContext<AuthContextValue>({
  user: null,
  isAuthenticated: false,
  setSession: () => undefined,
  clearSession: () => undefined,
});
