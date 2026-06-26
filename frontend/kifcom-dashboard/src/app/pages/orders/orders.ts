import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Api } from '../../core/services/api';
import { Chart, registerables } from 'chart.js';

Chart.register(...registerables);

@Component({
  selector: 'app-orders',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './orders.html',
  styleUrl: './orders.scss'
})
export class OrdersComponent implements OnInit {

  orders: any[] = [];
  codStats: any = null;
  villesData: any[] = [];
  graphiqueCree = false;

  constructor(private api: Api, private cdr: ChangeDetectorRef) {}

  ngOnInit(): void {
    this.chargerCommandes();
    this.chargerCodStats();
    this.chargerVilles();
  }

  chargerCommandes(): void {
    this.api.getOrders().subscribe({
      next: (res: any) => {
        this.orders = res.data;
        this.cdr.detectChanges();
      },
      error: (err: any) => console.error('Erreur orders:', err)
    });
  }

  chargerCodStats(): void {
    this.api.getCodStats().subscribe({
      next: (res: any) => {
        this.codStats = res.data;
        this.cdr.detectChanges();
        setTimeout(() => this.creerGraphiqueCod(), 200);
      }
    });
  }

  chargerVilles(): void {
    this.api.getOrdersParVille().subscribe({
      next: (res: any) => {
        this.villesData = res.data.slice(0, 8);
        this.cdr.detectChanges();
        setTimeout(() => this.creerGraphiqueVilles(), 200);
      }
    });
  }

  creerGraphiqueCod(): void {
    const canvas = document.getElementById('graphiqueCod') as HTMLCanvasElement;
    if (!canvas || !this.codStats || this.graphiqueCree) return;
    this.graphiqueCree = true;

    new Chart(canvas, {
      type: 'doughnut',
      data: {
        labels: ['Confirmées', 'En attente', 'Annulées', 'Remboursées'],
        datasets: [{
          data: [
            this.codStats.confirmes,
            this.codStats.en_attente,
            this.codStats.annules,
            this.codStats.rembourses
          ],
          backgroundColor: ['#22c55e', '#f59e0b', '#ef4444', '#6b7280']
        }]
      },
      options: {
        responsive: true,
        plugins: { legend: { position: 'bottom' } }
      }
    });
  }

  creerGraphiqueVilles(): void {
    const canvas = document.getElementById('graphiqueVilles') as HTMLCanvasElement;
    if (!canvas) return;

    new Chart(canvas, {
      type: 'bar',
      data: {
        labels: this.villesData.map((v: any) => v.ville),
        datasets: [{
          label: 'Revenue (MAD)',
          data: this.villesData.map((v: any) => v.revenue_mad),
          backgroundColor: '#8b5cf6'
        }]
      },
      options: {
        responsive: true,
        indexAxis: 'y',
        plugins: { legend: { display: false } },
        scales: { x: { beginAtZero: true } }
      }
    });
  }

  statut(status: string): string {
    const map: any = {
      'completed': 'Livré',
      'pending': 'En attente',
      'cancelled': 'Annulé',
      'refunded': 'Remboursé'
    };
    return map[status] || status;
  }

  badgeStatut(status: string): string {
    const map: any = {
      'completed': 'livre',
      'pending': 'attente',
      'cancelled': 'annule',
      'refunded': 'rembourse'
    };
    return map[status] || '';
  }
}