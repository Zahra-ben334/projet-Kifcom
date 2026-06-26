import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Api } from '../../core/services/api';
import { Chart, registerables } from 'chart.js';

Chart.register(...registerables);

@Component({
  selector: 'app-overview',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './overview.html',
  styleUrl: './overview.scss'
})
export class OverviewComponent implements OnInit {

  kpis: any = null;
  evolutionData: any[] = [];
  produitsData: any[] = [];
  pret = false;

  constructor(private api: Api, private cdr: ChangeDetectorRef) {}

  ngOnInit(): void {
    this.api.getOverview().subscribe({
      next: (res: any) => {
        this.kpis = res.data;
        this.cdr.detectChanges(); // Force Angular à mettre à jour l'interface
        this.chargerGraphiques();
      },
      error: (err: any) => console.error('Erreur:', err)
    });
  }

  chargerGraphiques(): void {
    this.api.getEvolution().subscribe({
      next: (res: any) => {
        this.evolutionData = res.data;
        this.verifierEtDessiner();
      }
    });

    this.api.getTopProducts(5).subscribe({
      next: (res: any) => {
        this.produitsData = res.data;
        this.verifierEtDessiner();
      }
    });
  }

  verifierEtDessiner(): void {
    if (this.evolutionData.length === 0 || this.produitsData.length === 0) return;
    if (this.pret) return;
    this.pret = true;
    this.cdr.detectChanges();
    setTimeout(() => {
      this.creerGraphiqueVentes();
      this.creerGraphiqueProduits();
    }, 200);
  }

  creerGraphiqueVentes(): void {
    const canvas = document.getElementById('graphiqueVentes') as HTMLCanvasElement;
    if (!canvas) { console.error('Canvas ventes non trouvé'); return; }
    new Chart(canvas, {
      type: 'line',
      data: {
        labels: this.evolutionData.map((d: any) => d.date),
        datasets: [{
          label: 'CA (MAD)',
          data: this.evolutionData.map((d: any) => d.revenue_mad),
          borderColor: '#3b82f6',
          backgroundColor: 'rgba(59,130,246,0.08)',
          tension: 0.4,
          fill: true
        }]
      },
      options: {
        responsive: true,
        plugins: { legend: { display: false } },
        scales: { y: { beginAtZero: true } }
      }
    });
    console.log('✅ Graphique ventes créé');
  }

  creerGraphiqueProduits(): void {
    const canvas = document.getElementById('graphiqueProduits') as HTMLCanvasElement;
    if (!canvas) { console.error('Canvas produits non trouvé'); return; }
    new Chart(canvas, {
      type: 'bar',
      data: {
        labels: this.produitsData.map((p: any) => p.name),
        datasets: [{
          label: 'Revenue (MAD)',
          data: this.produitsData.map((p: any) => p.revenue_mad),
          backgroundColor: ['#3b82f6','#8b5cf6','#06b6d4','#10b981','#f59e0b']
        }]
      },
      options: {
        responsive: true,
        plugins: { legend: { display: false } },
        scales: { y: { beginAtZero: true } }
      }
    });
    console.log('✅ Graphique produits créé');
  }
}