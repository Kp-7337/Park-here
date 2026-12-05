import { apiClient, tokenStorage } from './client';

export type UserRole = 'CUSTOMER' | 'OWNER' | 'ADMIN';
export type SupportedLanguage = 'en' | 'gu';

export interface UserProfile {
  id: string;
  email: string;
  full_name: string;
  phone: string;
  role: UserRole;
  preferred_language: SupportedLanguage;
  date_joined: string;
}

export interface AuthResponse {
  user: UserProfile;
  access: string;
  refresh: string;
}

export interface RegisterPayload {
  email: string;
  full_name: string;
  phone?: string;
  role: 'CUSTOMER' | 'OWNER';
  preferred_language?: SupportedLanguage;
  password: string;
}

export interface LoginPayload {
  email: string;
  password: string;
}

export async function registerUser(payload: RegisterPayload): Promise<AuthResponse> {
  const { data } = await apiClient.post<AuthResponse>('/auth/register/', payload);
  tokenStorage.setTokens(data.access, data.refresh);
  return data;
}

export async function loginUser(payload: LoginPayload): Promise<AuthResponse> {
  const { data } = await apiClient.post<AuthResponse>('/auth/login/', payload);
  tokenStorage.setTokens(data.access, data.refresh);
  return data;
}

export async function logoutUser(): Promise<void> {
  const refresh = tokenStorage.getRefresh();
  try {
    if (refresh) {
      await apiClient.post('/auth/logout/', { refresh });
    }
  } finally {
    tokenStorage.clear();
  }
}

export async function fetchMe(): Promise<UserProfile> {
  const { data } = await apiClient.get<UserProfile>('/me/');
  return data;
}
