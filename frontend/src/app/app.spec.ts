import { TestBed } from '@angular/core/testing';
import { provideTranslateService, TranslateLoader, TranslationObject } from '@ngx-translate/core';
import { Observable, of } from 'rxjs';
import { App } from './app';

class FakeTranslateLoader implements TranslateLoader {
  getTranslation(lang: string): Observable<TranslationObject> {
    if (lang === 'gu') {
      return of({
        APP: {
          BRAND: 'PARK HERE',
          TAGLINE: 'તમારો સ્લોટ શોધો. તમારી જગ્યા બુક કરો. સ્માર્ટ પાર્ક કરો.',
          STATUS_READY: 'પ્લેટફોર્મ ફાઉન્ડેશન તૈયાર છે',
          LANG_EN: 'English',
          LANG_GU: 'ગુજરાતી',
        },
      });
    }
    return of({
      APP: {
        BRAND: 'PARK HERE',
        TAGLINE: 'Find Your Slot. Book Your Space. Park Smart.',
        STATUS_READY: 'Platform Foundation Ready',
        LANG_EN: 'English',
        LANG_GU: 'ગુજરાતી',
      },
    });
  }
}

describe('App', () => {
  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [App],
      providers: [
        provideTranslateService({
          loader: { provide: TranslateLoader, useClass: FakeTranslateLoader },
          fallbackLang: 'en',
          lang: 'en',
        }),
      ],
    }).compileComponents();
  });

  it('should create the PARK HERE shell app', () => {
    const fixture = TestBed.createComponent(App);
    const app = fixture.componentInstance;
    expect(app).toBeTruthy();
  });

  it('should render PARK HERE brand and tagline in English and switch to Gujarati', async () => {
    const fixture = TestBed.createComponent(App);
    fixture.detectChanges();
    await fixture.whenStable();
    const compiled = fixture.nativeElement as HTMLElement;
    expect(compiled.querySelector('h1')?.textContent).toContain('PARK HERE');
    expect(compiled.querySelector('.ph-tagline')?.textContent).toContain(
      'Find Your Slot. Book Your Space. Park Smart.'
    );

    const buttons = compiled.querySelectorAll('.ph-lang-switch button');
    (buttons[1] as HTMLButtonElement).click();
    fixture.detectChanges();
    await fixture.whenStable();
    expect(compiled.querySelector('.ph-status')?.textContent).toContain('પ્લેટફોર્મ');
  });
});
