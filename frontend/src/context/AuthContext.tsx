import { ReactNode, useCallback, useState } from 'react';
import { UserProfile } from '../api/auth';
import { tokenStorage } from '../api/client';
import { AuthContext } from './auth-context';

export function AuthProvider({
  children,
  initialUser = null,
}: {
  children: ReactNode;
  initialUser?: UserProfile | null;
}) {
  const [user, setUser] = useState<UserProfile | null>(initialUser);

  const setSession = useCallback((nextUser: UserProfile, access: string, refresh: string) => {
    tokenStorage.setTokens(access, refresh);
    setUser(nextUser);
  }, []);

  const clearSession = useCallback(() => {
    tokenStorage.clear();
    setUser(null);
  }, []);

  return (
    <AuthContext.Provider
      value={{
        user,
        isAuthenticated: Boolean(user),
        setSession,
        clearSession,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}
