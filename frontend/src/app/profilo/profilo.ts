import { ChangeDetectionStrategy, Component, inject, signal } from '@angular/core';
import { HttpErrorResponse } from '@angular/common/http';
import { ProfiloService, ProfiloUtente } from '../services/profilo-service';

@Component({
  selector: 'app-profilo',
  standalone: true,
  imports: [],
  templateUrl: './profilo.html',
  styleUrl: './profilo.css',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class Profilo {
  private readonly profiloService = inject(ProfiloService);

  readonly profilo = signal<ProfiloUtente | null>(null);
  readonly errore = signal<string | null>(null);
  readonly saluto = signal('');
  readonly ora = signal('');
  readonly caricamento = signal(false);
  readonly caricamentoOra = signal(false);

  constructor() {
    this.carica();
  }

  carica(): void {
    this.errore.set(null);
    this.caricamento.set(true);

    this.profiloService.getProfilo().subscribe({
      next: (dati) => {
        this.profilo.set(dati);
        this.caricamento.set(false);
      },
      error: (err: HttpErrorResponse) => {
        this.errore.set(this.messaggioErrore(err));
        this.caricamento.set(false);
      },
    });
  }

  saluta(nome: string): void {
    const nomePulito = nome.trim();
    if (!nomePulito) {
      this.errore.set('Scrivi il tuo nome prima di inviare la richiesta.');
      return;
    }

    this.errore.set(null);
    this.profiloService.getSaluto(nomePulito).subscribe({
      next: (risposta) => this.saluto.set(risposta.messaggio),
      error: (err: HttpErrorResponse) => this.errore.set(this.messaggioErrore(err)),
    });
  }

  caricaOra(): void {
    this.errore.set(null);
    this.caricamentoOra.set(true);
    this.profiloService.getOra().subscribe({
      next: (risposta) => {
        this.ora.set(risposta.ora);
        this.caricamentoOra.set(false);
      },
      error: (err: HttpErrorResponse) => {
        this.errore.set(this.messaggioErrore(err));
        this.caricamentoOra.set(false);
      },
    });
  }

  private messaggioErrore(err: HttpErrorResponse): string {
    if (err.status === 0) {
      return 'Il server non risponde: controlla che Flask sia avviato e che apiUrl sia corretto.';
    }
    const messaggio = err.error?.errore;
    return typeof messaggio === 'string'
      ? messaggio
      : `Errore del server: ${err.status} - ${err.message}`;
  }
}