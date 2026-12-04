import { Routes } from '@angular/router';
import { Profilo } from './profilo/profilo';
import { TabellaCitta } from './tabella-citta/tabella-citta';
import { Media } from './media/media';

export const routes: Routes = [
  { path: '', redirectTo: 'profilo', pathMatch: 'full' },
  { path: 'profilo', component: Profilo },
  { path: 'citta', component: TabellaCitta },
  { path: 'media', component: Media },
  { path: '**', redirectTo: 'profilo' },
];
