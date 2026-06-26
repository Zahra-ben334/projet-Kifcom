import { Component } from '@angular/core';
import { RouterOutlet, RouterLink, RouterLinkActive } from '@angular/router';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-root',
  standalone: true,
  // On importe RouterOutlet pour afficher les pages
  // RouterLink pour les liens de navigation
  // RouterLinkActive pour mettre en surbrillance le lien actif
  imports: [RouterOutlet, RouterLink, RouterLinkActive, CommonModule],
  templateUrl: './app.html',
  styleUrl: './app.scss'
})
export class App {
  title = 'Kifcom 360';
  
  // Liste des pages dans le menu sidebar
  menuItems = [
    { path: '/overview',   label: 'Vue générale',  icon: '📊' },
    { path: '/campaigns',  label: 'Campagnes',      icon: '📢' },
    { path: '/orders',     label: 'Commandes',      icon: '🛒' },
    { path: '/products',   label: 'Produits',       icon: '📦' },
    { path: '/customers',  label: 'Clients',        icon: '👥' },
  ];
}