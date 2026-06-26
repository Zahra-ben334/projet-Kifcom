import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Api } from '../../core/services/api';
import { Chart, registerables } from 'chart.js';

Chart.register(...registerables);

@Component({
  selector: 'app-campaigns',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './campaigns.html',
  styleUrl: './campaigns.scss'
})
export class CampaignsComponent implements OnInit {

  summary: any = null;
  campaigns: any[] = [];
  graphiqueCree = false;

  constructor(private api: Api, private cdr: ChangeDetectorRef) {}

  ngOnInit(): void {
    this.chargerSummary();
    this.chargerCampagnes();
  }

  chargerSummary(): void {
    this.api.getCampaignsSummary().subscribe({
      next: (res: any) => {
        this.summary = res.data;
        this.cdr.detectChanges();
      },
      error: (err: any) => console.error('Erreur summary:', err)
    });
  }

  chargerCampagnes(): void {
    this.api.getCampaigns().subscribe({
      next: (res: any) => {
        // Regroupe par nom de campagne
        this.campaigns = this.regrouperParCampagne(res.data);
        this.cdr.detectChanges();
        setTimeout(() => this.creerGraphique(), 200);
      },
      error: (err: any) => console.error('Erreur campaigns:', err)
    });
  }

  regrouperParCampagne(data: any[]): any[] {
    // Additionne les métriques par nom de campagne
    const map: any = {};
    for (const row of data) {
      const nom = row.campaign_name;
      if (!map[nom]) {
        map[nom] = {
          campaign_name: nom,
          spend_mad: 0,
          impressions: 0,
          clicks: 0,
          leads: 0,
          purchases: 0,
          revenue_mad: 0
        };
      }
      map[nom].spend_mad     += row.spend_mad;
      map[nom].impressions   += row.impressions;
      map[nom].clicks        += row.clicks;
      map[nom].leads         += row.leads;
      map[nom].purchases     += row.purchases;
      map[nom].revenue_mad   += row.revenue_mad;
    }

    // Calcule ROAS et CPL pour chaque campagne
    return Object.values(map).map((c: any) => ({
      ...c,
      spend_mad:    Math.round(c.spend_mad),
      revenue_mad:  Math.round(c.revenue_mad),
      roas:         c.spend_mad > 0 ? +(c.revenue_mad / c.spend_mad).toFixed(2) : 0,
      cpl_mad:      c.leads > 0 ? +(c.spend_mad / c.leads).toFixed(2) : 0,
      ctr:          c.impressions > 0 ? +((c.clicks / c.impressions) * 100).toFixed(2) : 0
    })).sort((a: any, b: any) => b.spend_mad - a.spend_mad);
  }

  creerGraphique(): void {
    const canvas = document.getElementById('graphiqueCampagnes') as HTMLCanvasElement;
    if (!canvas || this.graphiqueCree) return;
    this.graphiqueCree = true;

    new Chart(canvas, {
      type: 'bar',
      data: {
        labels: this.campaigns.map((c: any) => c.campaign_name),
        datasets: [
          {
            label: 'Spend (MAD)',
            data: this.campaigns.map((c: any) => c.spend_mad),
            backgroundColor: '#3b82f6'
          },
          {
            label: 'Revenue (MAD)',
            data: this.campaigns.map((c: any) => c.revenue_mad),
            backgroundColor: '#10b981'
          }
        ]
      },
      options: {
        responsive: true,
        plugins: { legend: { display: true } },
        scales: { y: { beginAtZero: true } }
      }
    });
  }

  // Couleur selon la performance du ROAS
  couleurRoas(roas: number): string {
    if (roas >= 3) return 'bon';
    if (roas >= 1.5) return 'moyen';
    return 'mauvais';
  }
}