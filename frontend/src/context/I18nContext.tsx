import { ReactNode, useCallback, useEffect, useState } from 'react';
import { SupportedLanguage } from '../api/auth';
import { DEFAULT_EN, I18nContext, TranslationDict } from './i18n-context';

interface RawI18nFile {
  APP?: TranslationDict;
  [section: string]: TranslationDict | undefined;
}

function flattenTranslations(raw: RawI18nFile): TranslationDict {
  const flat: TranslationDict = {};
  for (const [section, entries] of Object.entries(raw)) {
    if (!entries || typeof entries !== 'object') {
      continue;
    }
    for (const [key, value] of Object.entries(entries)) {
      if (typeof value === 'string') {
        flat[`${section}.${key}`] = value;
      }
    }
  }
  return flat;
}

export function I18nProvider({ children }: { children: ReactNode }) {
  const [lang, setLang] = useState<SupportedLanguage>('en');
  const [dict, setDict] = useState<TranslationDict>(DEFAULT_EN);

  useEffect(() => {
    let active = true;
    const load = async () => {
      if (typeof fetch !== 'function') {
        return;
      }
      try {
        const res = await fetch(`/i18n/${lang}.json`);
        if (!res.ok) {
          return;
        }
        const raw = (await res.json()) as RawI18nFile;
        if (active) {
          setDict({ ...DEFAULT_EN, ...flattenTranslations(raw) });
        }
      } catch {
        if (active && lang === 'en') {
          setDict(DEFAULT_EN);
        }
      }
    };
    void load();
    return () => {
      active = false;
    };
  }, [lang]);

  const setLanguage = useCallback((nextLang: SupportedLanguage) => {
    setLang(nextLang);
  }, []);

  const t = useCallback((key: string): string => dict[key] ?? DEFAULT_EN[key] ?? key, [dict]);

  return <I18nContext.Provider value={{ lang, setLanguage, t }}>{children}</I18nContext.Provider>;
}
