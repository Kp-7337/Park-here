import axios, { AxiosError, InternalAxiosRequestConfig } from 'axios';
import { ENV } from '../config/env';

const ACCESS_KEY = 'park_here_access_token';
const REFRESH_KEY = 'park_here_refresh_token';

export const tokenStorage = {
  getAccess: (): string | null => localStorage.getItem(ACCESS_KEY),
  getRefresh: (): string | null => localStorage.getItem(REFRESH_KEY),
  setTokens: (access: string, refresh: string): void => {
    localStorage.setItem(ACCESS_KEY, access);
    localStorage.setItem(REFRESH_KEY, refresh);
  },
  clear: (): void => {
    localStorage.removeItem(ACCESS_KEY);
    localStorage.removeItem(REFRESH_KEY);
  },
};

export const apiClient = axios.create({
  baseURL: ENV.apiBaseUrl,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 15000,
});

apiClient.interceptors.request.use((config: InternalAxiosRequestConfig) => {
  const token = tokenStorage.getAccess();
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

interface RetryableConfig extends InternalAxiosRequestConfig {
  _retry?: boolean;
}

apiClient.interceptors.response.use(
  (response) => response,
  async (error: AxiosError) => {
    const original = error.config as RetryableConfig | undefined;
    const refresh = tokenStorage.getRefresh();
    if (error.response?.status === 401 && original && !original._retry && refresh) {
      original._retry = true;
      try {
        const res = await axios.post<{ access: string; refresh?: string }>(
          `${ENV.apiBaseUrl}/auth/refresh/`,
          { refresh }
        );
        tokenStorage.setTokens(res.data.access, res.data.refresh ?? refresh);
        original.headers.Authorization = `Bearer ${res.data.access}`;
        return apiClient(original);
      } catch {
        tokenStorage.clear();
      }
    }
    return Promise.reject(error);
  }
);
