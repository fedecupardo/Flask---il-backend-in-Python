import { ChangeDetectionStrategy, Component, computed, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { HttpErrorResponse } from '@angular/common/http';
import {
  Citta,
  ColonnaOrdinamento,
  DatiService,
  Regione,
  VersoOrdinamento,
} from '../services/dati-service';

@Component({
  selector: 'app-tabella-citta',
  standalone: true,
  imports: [FormsModule],
  templateUrl: './tabella-citta.html',
  styleUrl: './tabella-citta.css',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class TabellaCitta {
  private readonly datiService = inject(DatiService);

  readonly citta = signal<Citta[]>([]);
  readonly regioni = signal<Regione[]>([]);
  readonly errore = signal<string | null>(null);
  readonly filtro = signal('');
  readonly caricamento = signal(false);
  readonly colonnaOrdinata = signal<ColonnaOrdinamento | null>(null);
  readonly verso = signal<VersoOrdinamento>('asc');

  readonly cittaFiltrate = computed(() => {
    const testo = this.filtro().trim().toLowerCase();
    return this.citta().filter((elemento) =>
      elemento.citta.toLowerCase().includes(testo)
      || elemento.regione.toLowerCase().includes(testo)
    );
  });

  constructor() {
    this.caricaCitta();
    this.caricaRegioni();
  }

  caricaCitta(): void {
    this.caricamento.set(true);
    this.errore.set(null);

    this.datiService.getCitta(
      this.colonnaOrdinata() ?? undefined,
      this.verso()
    ).subscribe({
      next: (dati) => {
        this.citta.set(dati);
        this.caricamento.set(false);
      },
      error: (err: HttpErrorResponse) => {
        this.errore.set(this.messaggioErrore(err));
        this.caricamento.set(false);
      },
    });
  }

  ordina(colonna: ColonnaOrdinamento): void {
    if (this.colonnaOrdinata() === colonna) {
      this.verso.set(this.verso() === 'asc' ? 'desc' : 'asc');
    } else {
      this.colonnaOrdinata.set(colonna);
      this.verso.set('asc');
    }
    this.caricaCitta();
  }

  private caricaRegioni(): void {
    this.datiService.getRegioni().subscribe({
      next: (dati) => this.regioni.set(dati),
      error: (err: HttpErrorResponse) => this.errore.set(this.messaggioErrore(err)),
    });
  }

  private messaggioErrore(err: HttpErrorResponse): string {
    if (err.status === 0) {
      return 'Il server non risponde: avvia Flask e controlla apiUrl.';
    }
    const messaggio = err.error?.errore;
    return typeof messaggio === 'string' ? messaggio : `Errore del server: ${err.status}`;
  }
}