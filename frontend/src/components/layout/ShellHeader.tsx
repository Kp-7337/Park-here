import { CarFront, Globe } from 'lucide-react';
import { useTranslation } from '../../hooks/useTranslation';

export function ShellHeader() {
  const { lang, setLanguage, t } = useTranslation();

  return (
    <header className="flex flex-wrap items-center justify-between gap-4 bg-slate-900 px-6 py-4 text-slate-50 shadow-sm">
      <div className="flex items-center gap-3">
        <span
          className="inline-flex h-10 w-10 items-center justify-center rounded-lg bg-sky-600 text-white"
          aria-hidden="true"
        >
          <CarFront className="h-5 w-5" />
        </span>
        <div>
          <h1 className="m-0 text-lg font-bold tracking-wide text-white">{t('APP.BRAND')}</h1>
          <p className="m-0 text-xs text-slate-400">{t('APP.TAGLINE')}</p>
        </div>
      </div>

      <div className="flex items-center gap-2" role="group" aria-label="Language switcher">
        <Globe className="h-4 w-4 text-slate-400" aria-hidden="true" />
        <button
          type="button"
          onClick={() => setLanguage('en')}
          className={`cursor-pointer rounded-md border px-3 py-1.5 text-sm font-medium transition ${
            lang === 'en'
              ? 'border-sky-500 bg-sky-600 text-white'
              : 'border-slate-700 bg-slate-800 text-slate-200 hover:bg-slate-700'
          }`}
        >
          {t('APP.LANG_EN')}
        </button>
        <button
          type="button"
          onClick={() => setLanguage('gu')}
          className={`cursor-pointer rounded-md border px-3 py-1.5 text-sm font-medium transition ${
            lang === 'gu'
              ? 'border-sky-500 bg-sky-600 text-white'
              : 'border-slate-700 bg-slate-800 text-slate-200 hover:bg-slate-700'
          }`}
        >
          {t('APP.LANG_GU')}
        </button>
      </div>
    </header>
  );
}
