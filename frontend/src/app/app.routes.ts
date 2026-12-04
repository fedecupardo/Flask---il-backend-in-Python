import { Routes } from '@angular/router';
import { Profilo } from './profilo/profilo';

export const routes: Routes = [
  { path: '', redirectTo: 'profilo', pathMatch: 'full' },
  { path: 'profilo', component: Profilo },
  { path: '**', redirectTo: 'profilo' },
];