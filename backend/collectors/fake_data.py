from datetime import datetime, timedelta
import random
from models.database import db, Campaign, Order, Product, Customer, WebSession

CAMPAGNES = [
    "Campagne Ramadan 2024",
    "Promo Eid Al Fitr",
    "Campagne Été Maroc",
    "Black Friday Maroc",
    "Campagne Produit Principal"
]

VILLES_MAROC = [
    "Casablanca", "Rabat", "Marrakech", "Tanger",
    "Fès", "Agadir", "Meknès", "Oujda", "Tétouan"
]

PRODUITS_NOMS = [
    "Crème visage naturelle",
    "Sérum vitamine C",
    "Huile d'argan pure",
    "Masque cheveux kératine",
    "Gel douche argan",
    "Lotion corps hydratante"
]

SOURCES_TRAFIC = [
    ('facebook', 'cpc'),
    ('google', 'organic'),
    ('google', 'cpc'),
    ('direct', 'none'),
    ('instagram', 'cpc')
]

def generer_customers(nb=50):
    """Génère des clients fictifs."""
    lignes = []
    segments = ['VIP', 'régulier', 'inactif']
    poids = [0.2, 0.5, 0.3]

    for i in range(nb):
        total_orders = random.randint(1, 15)
        total_spent = round(random.uniform(100, 5000), 2)
        lignes.append({
            'source': random.choice(['shopify', 'woocommerce']),
            'customer_id': f"cust_{1000 + i}",
            'email': f"client{i}@example.ma",
            'phone': f"+212 6{random.randint(10000000, 99999999)}",
            'city': random.choice(VILLES_MAROC),
            'region': random.choice(VILLES_MAROC),
            'total_orders': total_orders,
            'total_spent_mad': total_spent,
            'first_order_date': datetime.now() - timedelta(days=random.randint(30, 365)),
            'last_order_date': datetime.now() - timedelta(days=random.randint(0, 30)),
            'is_repeat': total_orders > 1,
            'segment': random.choices(segments, poids)[0]
        })
    return lignes

def peupler_base(app):
    with app.app_context():
        print("🗑️  Nettoyage des tables...")
        Campaign.query.delete()
        Order.query.delete()
        Product.query.delete()
        WebSession.query.delete()
        db.session.commit()

        # Campagnes
        print("📊 Insertion campagnes Meta...")
        for campagne in CAMPAGNES:
            for i in range(30):
                date = datetime.now().date() - timedelta(days=i)
                spend_mad = round(random.uniform(200, 1500), 2)
                impressions = random.randint(5000, 50000)
                clicks = random.randint(100, 2000)
                leads = random.randint(10, 150)
                purchases = random.randint(2, 30)
                revenue_mad = round(purchases * random.uniform(150, 500), 2)
                roas = round(revenue_mad / spend_mad, 2) if spend_mad > 0 else 0
                cpl_mad = round(spend_mad / leads, 2) if leads > 0 else 0
                cpc_mad = round(spend_mad / clicks, 2) if clicks > 0 else 0
                ctr = round((clicks / impressions) * 100, 2) if impressions > 0 else 0
                c = Campaign(
                    source='meta',
                    campaign_id=f"meta_{campagne[:5].replace(' ', '_')}_{i}",
                    campaign_name=campagne,
                    date=date,
                    spend_usd=round(spend_mad / 10.05, 2),
                    spend_mad=spend_mad,
                    impressions=impressions,
                    clicks=clicks,
                    leads=leads,
                    purchases=purchases,
                    revenue_mad=revenue_mad,
                    roas=roas,
                    cpl_mad=cpl_mad,
                    cpc_mad=cpc_mad,
                    ctr=ctr
                )
                db.session.add(c)
        db.session.commit()
        print("   ✅ Campagnes insérées")

        # Clients
        print("👥 Insertion clients...")
        Customer.query.delete()
        db.session.commit()
        for data in generer_customers(50):
            c = Customer(**data)
            db.session.add(c)
        db.session.commit()
        print("   ✅ Clients insérés")

        # Commandes
        print("🛒 Insertion commandes...")
        statuts = ['completed', 'pending', 'cancelled', 'refunded']
        poids = [0.65, 0.20, 0.10, 0.05]
        for i in range(200):
            date = datetime.now() - timedelta(days=random.randint(0, 30), hours=random.randint(0, 23))
            is_cod = random.random() < 0.80
            status = random.choices(statuts, poids)[0]
            ville = random.choice(VILLES_MAROC)
            o = Order(
                source=random.choice(['shopify', 'woocommerce']),
                order_id=f"ord_{1000 + i}",
                order_date=date,
                status=status,
                payment_method='cod' if is_cod else 'card',
                is_cod=is_cod,
                amount_mad=round(random.uniform(100, 800), 2),
                shipping_mad=round(random.uniform(20, 50), 2),
                discount_mad=round(random.uniform(0, 50), 2),
                city=ville,
                region=ville
            )
            db.session.add(o)
        db.session.commit()
        print("   ✅ Commandes insérées")

        # Produits
        print("📦 Insertion produits...")
        for i, nom in enumerate(PRODUITS_NOMS):
            total_sold = random.randint(50, 500)
            price_mad = round(random.uniform(80, 350), 2)
            p = Product(
                source=random.choice(['shopify', 'woocommerce']),
                product_id=f"prod_{100 + i}",
                name=nom,
                category='Cosmétiques',
                price_mad=price_mad,
                stock=random.randint(0, 200),
                total_sold=total_sold,
                total_revenue_mad=round(total_sold * price_mad, 2),
                return_count=random.randint(0, 20)
            )
            db.session.add(p)
        db.session.commit()
        print("   ✅ Produits insérés")

        # Sessions GA4
        print("🌐 Insertion sessions GA4...")
        for i in range(30):
            date = datetime.now().date() - timedelta(days=i)
            for source, medium in SOURCES_TRAFIC:
                sessions = random.randint(100, 2000)
                users = int(sessions * random.uniform(0.7, 0.9))
                s = WebSession(
                    date=date,
                    source=source,
                    medium=medium,
                    campaign=f'campagne_{source}',
                    sessions=sessions,
                    users=users,
                    new_users=int(users * random.uniform(0.4, 0.7)),
                    bounce_rate=round(random.uniform(30, 70), 2),
                    avg_session_duration=round(random.uniform(60, 300), 2),
                    conversions=random.randint(5, 50)
                )
                db.session.add(s)
        db.session.commit()
        print("   ✅ Sessions insérées")

        print("\n✅ Base de données peuplée avec succès !")