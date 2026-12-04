import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../environments/environment';

export interface ProfiloUtente {
  nome: string;
  ruolo: string;
  linguaggi: string[];
}

export interface RispostaSaluto {
  messaggio: string;
}

export interface OraServer {
  ora: string;
}

@Injectable({ providedIn: 'root' })
export class ProfiloService {
  private readonly http = inject(HttpClient);
  private readonly apiUrl = environment.apiUrl;

  getProfilo(): Observable<ProfiloUtente> {
    return this.http.get<ProfiloUtente>(`${this.apiUrl}/profilo`);
  }

  getSaluto(nome: string): Observable<RispostaSaluto> {
    return this.http.get<RispostaSaluto>(
      `${this.apiUrl}/saluto/${encodeURIComponent(nome)}`
    );
  }

  getOra(): Observable<OraServer> {
    return this.http.get<OraServer>(`${this.apiUrl}/ora`);
  }
}