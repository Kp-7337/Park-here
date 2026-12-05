import { createContext } from 'react';
import { SupportedLanguage } from '../api/auth';

export type TranslationDict = Record<string, string>;

export const DEFAULT_EN: TranslationDict = {
  'APP.BRAND': 'PARK HERE',
  'APP.TAGLINE': 'Find Your Slot. Book Your Space. Park Smart.',
  'APP.STATUS_READY': 'Platform Foundation Ready',
  'APP.LANG_EN': 'English',
  'APP.LANG_GU': 'ગુજરાતી',
};

export interface I18nContextValue {
  lang: SupportedLanguage;
  setLanguage: (lang: SupportedLanguage) => void;
  t: (key: string) => string;
}

export const I18nContext = createContext<I18nContextValue>({
  lang: 'en',
  setLanguage: () => undefined,
  t: (key: string) => DEFAULT_EN[key] ?? key,
});
