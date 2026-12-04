import { Injectable, inject } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../environments/environment';

export interface Citta {
  citta: string;
  regione: string;
  popolazione: number;
}

export interface Regione {
  regione: string;
  popolazione: number;
}

export type ColonnaOrdinamento = 'citta' | 'regione' | 'popolazione';
export type VersoOrdinamento = 'asc' | 'desc';

@Injectable({ providedIn: 'root' })
export class DatiService {
  private readonly http = inject(HttpClient);
  private readonly apiUrl = environment.apiUrl;

  getCitta(ordina?: ColonnaOrdinamento, verso: VersoOrdinamento = 'asc'): Observable<Citta[]> {
    let params = new HttpParams();
    if (ordina) {
      params = params.set('ordina', ordina).set('verso', verso);
    }
    return this.http.get<Citta[]>(`${this.apiUrl}/dati`, { params });
  }

  getRegioni(): Observable<Regione[]> {
    return this.http.get<Regione[]>(`${this.apiUrl}/regioni`);
  }
}