import { ChangeDetectionStrategy, Component, inject, signal } from '@angular/core';
import { HttpErrorResponse } from '@angular/common/http';
import { MediaService, RisultatoMedia } from '../services/media-service';

@Component({
  selector: 'app-media',
  standalone: true,
  imports: [],
  templateUrl: './media.html',
  styleUrl: './media.css',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class Media {
  private readonly mediaService = inject(MediaService);

  readonly risultato = signal<RisultatoMedia | null>(null);
  readonly errore = signal<string | null>(null);
  readonly caricamento = signal(false);

  calcola(testo: string): void {
    const input = testo.trim();
    const voti = input === ''
      ? []
      : input.split(',').map((valore) =>
          valore.trim() === '' ? Number.NaN : Number(valore.trim())
        );

    this.errore.set(null);
    this.risultato.set(null);
    this.caricamento.set(true);

    this.mediaService.calcolaMedia(voti).subscribe({
      next: (dati) => {
        this.risultato.set(dati);
        this.caricamento.set(false);
      },
      error: (err: HttpErrorResponse) => {
        const messaggio = err.error?.errore;
        this.errore.set(
          typeof messaggio === 'string'
            ? messaggio
            : err.status === 0
              ? 'Il server non risponde: controlla la connessione.'
              : `Errore del server: ${err.status}`
        );
        this.caricamento.set(false);
      },
    });
  }
}