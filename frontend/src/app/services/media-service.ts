import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../environments/environment';

export interface RisultatoMedia {
  media: number;
  quanti: number;
}

@Injectable({ providedIn: 'root' })
export class MediaService {
  private readonly http = inject(HttpClient);

  calcolaMedia(voti: number[]): Observable<RisultatoMedia> {
    return this.http.post<RisultatoMedia>(`${environment.apiUrl}/media`, { voti });
  }
}