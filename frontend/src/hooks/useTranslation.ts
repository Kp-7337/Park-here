import { useContext } from 'react';
import { I18nContext, I18nContextValue } from '../context/i18n-context';

export function useTranslation(): I18nContextValue {
  return useContext(I18nContext);
}
