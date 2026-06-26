from flask import Blueprint, jsonify, request
from models.database import db, Campaign, Order, Product, Customer
from sqlalchemy import func
from datetime import datetime, timedelta

overview_bp = Blueprint('overview', __name__)

@overview_bp.route('/', methods=['GET'])
def get_overview():
    date_start = request.args.get('date_start',
        (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d'))
    date_end = request.args.get('date_end',
        datetime.now().strftime('%Y-%m-%d'))

    # Commandes
    orders_query = Order.query.filter(
        Order.order_date >= date_start,
        Order.order_date <= date_end
    )
    total_orders = orders_query.count()
    revenue = orders_query.filter(
        Order.status == 'completed'
    ).with_entities(func.sum(Order.amount_mad)).scalar() or 0
    aov = round(revenue / total_orders, 2) if total_orders > 0 else 0

    # COD
    total_cod = orders_query.filter(Order.is_cod == True).count()
    cod_confirmes = orders_query.filter(
        Order.is_cod == True,
        Order.status == 'completed'
    ).count()
    taux_cod = round(cod_confirmes / total_cod * 100, 2) if total_cod > 0 else 0

    # Campagnes
    camps = Campaign.query.filter(
        Campaign.date >= date_start,
        Campaign.date <= date_end
    )
    total_spend = camps.with_entities(func.sum(Campaign.spend_mad)).scalar() or 0
    total_leads = camps.with_entities(func.sum(Campaign.leads)).scalar() or 0
    avg_roas = camps.with_entities(func.avg(Campaign.roas)).scalar() or 0
    avg_cpl = camps.with_entities(func.avg(Campaign.cpl_mad)).scalar() or 0

    # Produits
    top_product = Product.query.order_by(Product.total_revenue_mad.desc()).first()
    total_customers = Customer.query.count()

    return jsonify({
        'success': True,
        'data': {
            'chiffre_affaires_mad': round(revenue, 2),
            'total_commandes': total_orders,
            'panier_moyen_mad': aov,
            'total_commandes_cod': total_cod,
            'cod_confirmes': cod_confirmes,
            'taux_confirmation_cod': taux_cod,
            'total_spend_mad': round(total_spend, 2),
            'total_leads': int(total_leads),
            'roas_moyen': round(avg_roas, 2),
            'cpl_moyen_mad': round(avg_cpl, 2),
            'top_produit': top_product.name if top_product else None,
            'total_clients': total_customers
        }
    })


@overview_bp.route('/evolution', methods=['GET'])
def get_evolution():
    date_start = request.args.get('date_start',
        (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d'))
    date_end = request.args.get('date_end',
        datetime.now().strftime('%Y-%m-%d'))

    ventes = db.session.query(
        func.date(Order.order_date).label('date'),
        func.sum(Order.amount_mad).label('revenue'),
        func.count(Order.id).label('commandes')
    ).filter(
        Order.order_date >= date_start,
        Order.order_date <= date_end,
        Order.status == 'completed'
    ).group_by(
        func.date(Order.order_date)
    ).order_by(
        func.date(Order.order_date)
    ).all()

    return jsonify({
        'success': True,
        'data': [{
            'date': str(row.date),
            'revenue_mad': round(row.revenue or 0, 2),
            'commandes': row.commandes
        } for row in ventes]
    })