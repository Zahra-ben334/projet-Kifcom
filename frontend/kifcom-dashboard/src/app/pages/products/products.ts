import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Api } from '../../core/services/api';
import { Chart, registerables } from 'chart.js';

Chart.register(...registerables);

@Component({
  selector: 'app-products',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './products.html',
  styleUrl: './products.scss'
})
export class ProductsComponent implements OnInit {

  products: any[] = [];
  graphiqueCree = false;

  constructor(private api: Api, private cdr: ChangeDetectorRef) {}

  ngOnInit(): void {
    this.api.getProducts().subscribe({
      next: (res: any) => {
        this.products = res.data;
        this.cdr.detectChanges();
        setTimeout(() => this.creerGraphique(), 200);
      },
      error: (err: any) => console.error('Erreur products:', err)
    });
  }

  creerGraphique(): void {
    const canvas = document.getElementById('graphiqueProduits') as HTMLCanvasElement;
    if (!canvas || this.graphiqueCree) return;
    this.graphiqueCree = true;

    const top5 = this.products.slice(0, 5);

    new Chart(canvas, {
      type: 'bar',
      data: {
        labels: top5.map((p: any) => p.name),
        datasets: [
          {
            label: 'Revenue (MAD)',
            data: top5.map((p: any) => p.total_revenue_mad),
            backgroundColor: '#3b82f6'
          },
          {
            label: 'Unités vendues',
            data: top5.map((p: any) => p.total_sold),
            backgroundColor: '#10b981',
            yAxisID: 'y2'
          }
        ]
      },
      options: {
        responsive: true,
        plugins: { legend: { display: true } },
        scales: {
          y:  { beginAtZero: true, position: 'left' },
          y2: { beginAtZero: true, position: 'right', grid: { drawOnChartArea: false } }
        }
      }
    });
  }

  badgeStock(stock: number): string {
    if (stock === 0) return 'rupture';
    if (stock < 10) return 'faible';
    return 'ok';
  }

  labelStock(stock: number): string {
    if (stock === 0) return 'Rupture';
    if (stock < 10) return 'Faible';
    return 'OK';
  }

  totalRevenue(): number {
    return this.products.reduce((sum: number, p: any) => sum + p.total_revenue_mad, 0);
  }

  contribution(revenue: number): number {
    const total = this.totalRevenue();
    return total > 0 ? Math.round((revenue / total) * 100) : 0;
  }
}