import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Api } from '../../core/services/api';
import { Chart, registerables } from 'chart.js';

Chart.register(...registerables);

@Component({
  selector: 'app-customers',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './customers.html',
  styleUrl: './customers.scss'
})
export class CustomersComponent implements OnInit {

  customers: any[] = [];
  segments: any[] = [];
  graphiqueCree = false;

  constructor(private api: Api, private cdr: ChangeDetectorRef) {}

  ngOnInit(): void {
    this.chargerClients();
    this.chargerSegments();
  }

  chargerClients(): void {
    this.api.getCustomers().subscribe({
      next: (res: any) => {
        this.customers = res.data;
        this.cdr.detectChanges();
      },
      error: (err: any) => console.error('Erreur customers:', err)
    });
  }

  chargerSegments(): void {
    this.api.getSegments().subscribe({
      next: (res: any) => {
        this.segments = res.data;
        this.cdr.detectChanges();
        setTimeout(() => this.creerGraphique(), 200);
      },
      error: (err: any) => console.error('Erreur segments:', err)
    });
  }

  creerGraphique(): void {
    const canvas = document.getElementById('graphiqueSegments') as HTMLCanvasElement;
    if (!canvas || this.graphiqueCree || this.segments.length === 0) return;
    this.graphiqueCree = true;

    new Chart(canvas, {
      type: 'pie',
      data: {
        labels: this.segments.map((s: any) => s.segment),
        datasets: [{
          data: this.segments.map((s: any) => s.count),
          backgroundColor: ['#3b82f6', '#10b981', '#f59e0b', '#ef4444']
        }]
      },
      options: {
        responsive: true,
        plugins: { legend: { position: 'bottom' } }
      }
    });
  }

  badgeSegment(segment: string): string {
    const map: any = {
      'VIP': 'vip',
      'régulier': 'regulier',
      'inactif': 'inactif'
    };
    return map[segment] || 'autre';
  }
}