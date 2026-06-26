import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class Api {

  private baseUrl = 'http://localhost:5000/api';

  constructor(private http: HttpClient) {}

  // ── Overview ──
  getOverview(dateStart?: string, dateEnd?: string): Observable<any> {
    let params = new HttpParams();
    if (dateStart) params = params.set('date_start', dateStart);
    if (dateEnd) params = params.set('date_end', dateEnd);
    return this.http.get(`${this.baseUrl}/overview/`, { params });
  }

  getEvolution(dateStart?: string, dateEnd?: string): Observable<any> {
    let params = new HttpParams();
    if (dateStart) params = params.set('date_start', dateStart);
    if (dateEnd) params = params.set('date_end', dateEnd);
    return this.http.get(`${this.baseUrl}/overview/evolution`, { params });
  }

  // ── Campagnes ──
  getCampaigns(filters?: any): Observable<any> {
    return this.http.get(`${this.baseUrl}/campaigns/`, { params: filters });
  }

  getCampaignsSummary(filters?: any): Observable<any> {
    return this.http.get(`${this.baseUrl}/campaigns/summary`, { params: filters });
  }

  // ── Commandes ──
  getOrders(filters?: any): Observable<any> {
    return this.http.get(`${this.baseUrl}/orders/`, { params: filters });
  }

  getCodStats(): Observable<any> {
    return this.http.get(`${this.baseUrl}/orders/cod-stats`);
  }

  getOrdersParVille(): Observable<any> {
    return this.http.get(`${this.baseUrl}/orders/par-ville`);
  }

  // ── Produits ──
  getProducts(): Observable<any> {
    return this.http.get(`${this.baseUrl}/products/`);
  }

  getTopProducts(limit = 5): Observable<any> {
    return this.http.get(`${this.baseUrl}/products/top?limit=${limit}`);
  }

  // ── Clients ──
  getCustomers(): Observable<any> {
    return this.http.get(`${this.baseUrl}/customers/`);
  }

  getSegments(): Observable<any> {
    return this.http.get(`${this.baseUrl}/customers/segments`);
  }

  // ── Insights ──
  getInsights(): Observable<any> {
    return this.http.get(`${this.baseUrl}/insights/`);
  }
}