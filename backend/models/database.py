from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

# ─────────────────────────────────────────
# TABLE : Campagnes publicitaires (Meta + GA4)
# ─────────────────────────────────────────
class Campaign(db.Model):
    __tablename__ = 'campaigns'
    
    id = db.Column(db.Integer, primary_key=True)
    source = db.Column(db.String(20))        # 'meta' ou 'ga4'
    campaign_id = db.Column(db.String(100))  # ID original de la plateforme
    campaign_name = db.Column(db.String(255))
    date = db.Column(db.Date)
    spend_usd = db.Column(db.Float, default=0)   # montant original
    spend_mad = db.Column(db.Float, default=0)   # converti en MAD
    impressions = db.Column(db.Integer, default=0)
    clicks = db.Column(db.Integer, default=0)
    leads = db.Column(db.Integer, default=0)
    purchases = db.Column(db.Integer, default=0)
    revenue_mad = db.Column(db.Float, default=0)
    roas = db.Column(db.Float, default=0)
    cpl_mad = db.Column(db.Float, default=0)     # coût par lead en MAD
    cpc_mad = db.Column(db.Float, default=0)     # coût par clic en MAD
    ctr = db.Column(db.Float, default=0)         # taux de clic
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# ─────────────────────────────────────────
# TABLE : Commandes (Shopify + WooCommerce)
# ─────────────────────────────────────────
class Order(db.Model):
    __tablename__ = 'orders'
    
    id = db.Column(db.Integer, primary_key=True)
    source = db.Column(db.String(20))             # 'shopify' ou 'woocommerce'
    order_id = db.Column(db.String(100))          # ID original
    order_date = db.Column(db.DateTime)
    status = db.Column(db.String(50))             # completed, pending, cancelled...
    payment_method = db.Column(db.String(50))     # cod, card, virement...
    is_cod = db.Column(db.Boolean, default=False) # Cash on Delivery ?
    amount_mad = db.Column(db.Float, default=0)
    shipping_mad = db.Column(db.Float, default=0)
    discount_mad = db.Column(db.Float, default=0)
    customer_id = db.Column(db.Integer, db.ForeignKey('customers.id'))
    city = db.Column(db.String(100))              # ville livraison (important Maroc)
    region = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# ─────────────────────────────────────────
# TABLE : Produits
# ─────────────────────────────────────────
class Product(db.Model):
    __tablename__ = 'products'
    
    id = db.Column(db.Integer, primary_key=True)
    source = db.Column(db.String(20))
    product_id = db.Column(db.String(100))
    name = db.Column(db.String(255))
    category = db.Column(db.String(100))
    price_mad = db.Column(db.Float, default=0)
    stock = db.Column(db.Integer, default=0)
    total_sold = db.Column(db.Integer, default=0)
    total_revenue_mad = db.Column(db.Float, default=0)
    return_count = db.Column(db.Integer, default=0)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# ─────────────────────────────────────────
# TABLE : Clients
# ─────────────────────────────────────────
class Customer(db.Model):
    __tablename__ = 'customers'
    
    id = db.Column(db.Integer, primary_key=True)
    source = db.Column(db.String(20))
    customer_id = db.Column(db.String(100))
    email = db.Column(db.String(255))
    phone = db.Column(db.String(50))
    city = db.Column(db.String(100))
    region = db.Column(db.String(100))
    total_orders = db.Column(db.Integer, default=0)
    total_spent_mad = db.Column(db.Float, default=0)
    first_order_date = db.Column(db.DateTime)
    last_order_date = db.Column(db.DateTime)
    is_repeat = db.Column(db.Boolean, default=False)  # client fidèle ?
    segment = db.Column(db.String(50))                # VIP, régulier, inactif
    orders = db.relationship('Order', backref='customer', lazy=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# ─────────────────────────────────────────
# TABLE : Sessions web (GA4)
# ─────────────────────────────────────────
class WebSession(db.Model):
    __tablename__ = 'web_sessions'
    
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date)
    source = db.Column(db.String(100))    # organic, paid, direct...
    medium = db.Column(db.String(100))
    campaign = db.Column(db.String(255))
    sessions = db.Column(db.Integer, default=0)
    users = db.Column(db.Integer, default=0)
    new_users = db.Column(db.Integer, default=0)
    bounce_rate = db.Column(db.Float, default=0)
    avg_session_duration = db.Column(db.Float, default=0)
    conversions = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# ─────────────────────────────────────────
# TABLE : Insights IA générés
# ─────────────────────────────────────────
class Insight(db.Model):
    __tablename__ = 'insights'
    
    id = db.Column(db.Integer, primary_key=True)
    type = db.Column(db.String(50))        # 'anomaly', 'recommendation', 'alert'
    severity = db.Column(db.String(20))    # 'info', 'warning', 'critical'
    category = db.Column(db.String(50))   # 'campaign', 'sales', 'product'...
    title = db.Column(db.String(255))
    description = db.Column(db.Text)
    action = db.Column(db.Text)           # action recommandée
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)