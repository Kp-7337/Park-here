import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { apiClient, tokenStorage } from './api/client';
import { ProtectedRoute } from './components/routing/ProtectedRoute';
import { AuthProvider } from './context/AuthContext';
import { I18nProvider } from './context/I18nContext';
import App from './App';

const EN_MOCK = {
  APP: {
    BRAND: 'PARK HERE',
    TAGLINE: 'Find Your Slot. Book Your Space. Park Smart.',
    STATUS_READY: 'Platform Foundation Ready',
    LANG_EN: 'English',
    LANG_GU: 'ગુજરાતી',
  },
};

const GU_MOCK = {
  APP: {
    BRAND: 'PARK HERE',
    TAGLINE: 'તમારો સ્લોટ શોધો. તમારી જગ્યા બુક કરો. સ્માર્ટ પાર્ક કરો.',
    STATUS_READY: 'પ્લેટફોર્મ ફાઉન્ડેશન તૈયાર છે',
    LANG_EN: 'English',
    LANG_GU: 'ગુજરાતી',
  },
};

describe('PARK HERE React Shell', () => {
  beforeEach(() => {
    localStorage.clear();
    vi.stubGlobal(
      'fetch',
      vi.fn(async (input: RequestInfo | URL) => {
        const url = String(input);
        const payload = url.includes('gu.json') ? GU_MOCK : EN_MOCK;
        return new Response(JSON.stringify(payload), {
          status: 200,
          headers: { 'Content-Type': 'application/json' },
        });
      })
    );
  });

  afterEach(() => {
    vi.unstubAllGlobals();
    localStorage.clear();
  });

  it('renders PARK HERE branding and switches from English to Gujarati', async () => {
    const user = userEvent.setup();
    render(
      <I18nProvider>
        <AuthProvider>
          <MemoryRouter>
            <App />
          </MemoryRouter>
        </AuthProvider>
      </I18nProvider>
    );

    expect(screen.getByRole('heading', { name: 'PARK HERE' })).toBeInTheDocument();
    expect(screen.getByText('Find Your Slot. Book Your Space. Park Smart.')).toBeInTheDocument();
    expect(screen.getByText('Platform Foundation Ready')).toBeInTheDocument();

    await user.click(screen.getByRole('button', { name: 'ગુજરાતી' }));

    await waitFor(() => {
      expect(screen.getByText('પ્લેટફોર્મ ફાઉન્ડેશન તૈયાર છે')).toBeInTheDocument();
    });
  });

  it('attaches JWT bearer token in Axios request interceptor', async () => {
    tokenStorage.setTokens('sample-access-jwt', 'sample-refresh-jwt');
    const handlers = (
      apiClient.interceptors.request as unknown as {
        handlers: { fulfilled: (cfg: Record<string, unknown>) => Record<string, unknown> }[];
      }
    ).handlers;
    const processed = handlers[0].fulfilled({ headers: {} });
    expect((processed.headers as Record<string, string>).Authorization).toBe(
      'Bearer sample-access-jwt'
    );
  });

  it('enforces role-based access in ProtectedRoute', () => {
    render(
      <AuthProvider
        initialUser={{
          id: 'u-1',
          email: 'driver@parkhere.io',
          full_name: 'Driver One',
          phone: '',
          role: 'CUSTOMER',
          preferred_language: 'en',
          date_joined: '2026-12-05T00:00:00Z',
        }}
      >
        <MemoryRouter initialEntries={['/owner']}>
          <Routes>
            <Route path="/" element={<div>Public Home</div>} />
            <Route
              path="/owner"
              element={
                <ProtectedRoute allowedRoles={['OWNER']}>
                  <div>Owner Console</div>
                </ProtectedRoute>
              }
            />
          </Routes>
        </MemoryRouter>
      </AuthProvider>
    );

    expect(screen.getByText('Public Home')).toBeInTheDocument();
    expect(screen.queryByText('Owner Console')).not.toBeInTheDocument();
  });
});
