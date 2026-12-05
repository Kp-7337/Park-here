import { ShieldCheck } from 'lucide-react';
import { useTranslation } from '../hooks/useTranslation';

export function HomePage() {
  const { t } = useTranslation();

  return (
    <section className="mx-auto max-w-4xl rounded-xl border border-slate-200 bg-white p-6 shadow-xs">
      <div className="flex items-center gap-2 text-emerald-700">
        <ShieldCheck className="h-5 w-5" aria-hidden="true" />
        <p className="ph-status m-0 text-base font-semibold text-slate-900">
          {t('APP.STATUS_READY')}
        </p>
      </div>
    </section>
  );
}
