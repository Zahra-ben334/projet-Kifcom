import { Routes } from '@angular/router';
import { OverviewComponent } from './pages/overview/overview';
import { CampaignsComponent } from './pages/campaigns/campaigns';
import { OrdersComponent } from './pages/orders/orders';
import { ProductsComponent } from './pages/products/products';
import { CustomersComponent } from './pages/customers/customers';

export const routes: Routes = [
  // Page par défaut → redirige vers overview
  { path: '', redirectTo: 'overview', pathMatch: 'full' },
  
  // Pages du dashboard
  { path: 'overview',   component: OverviewComponent },
  { path: 'campaigns',  component: CampaignsComponent },
  { path: 'orders',     component: OrdersComponent },
  { path: 'products',   component: ProductsComponent },
  { path: 'customers',  component: CustomersComponent },
  
  // Page inconnue → redirige vers overview
  { path: '**', redirectTo: 'overview' }
];