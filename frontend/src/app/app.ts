import { Component, inject, signal } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { TranslatePipe, TranslateService } from '@ngx-translate/core';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet, TranslatePipe],
  templateUrl: './app.html',
  styleUrl: './app.scss',
})
export class App {
  private readonly translate = inject(TranslateService);
  protected readonly currentLang = signal<'en' | 'gu'>('en');

  constructor() {
    this.translate.addLangs(['en', 'gu']);
    this.translate.setFallbackLang('en');
    this.translate.use('en');
  }

  protected setLanguage(lang: 'en' | 'gu'): void {
    this.currentLang.set(lang);
    this.translate.use(lang);
  }
}
