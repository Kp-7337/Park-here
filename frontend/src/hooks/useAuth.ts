import { useContext } from 'react';
import { AuthContext, AuthContextValue } from '../context/auth-context';

export function useAuth(): AuthContextValue {
  return useContext(AuthContext);
}
