from flask import Blueprint, jsonify, request
from models.database import db, Order
from sqlalchemy import func
from datetime import datetime, timedelta

orders_bp = Blueprint('orders', __name__)

@orders_bp.route('/', methods=['GET'])
def get_orders():
    date_start = request.args.get('date_start',
        (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d'))
    date_end = request.args.get('date_end',
        datetime.now().strftime('%Y-%m-%d'))
    source = request.args.get('source', 'all')
    status = request.args.get('status', 'all')

    query = Order.query.filter(
        Order.order_date >= date_start,
        Order.order_date <= date_end
    )
    if source != 'all':
        query = query.filter(Order.source == source)
    if status != 'all':
        query = query.filter(Order.status == status)

    orders = query.order_by(Order.order_date.desc()).limit(100).all()

    return jsonify({
        'success': True,
        'count': len(orders),
        'data': [{
            'id': o.id,
            'source': o.source,
            'order_id': o.order_id,
            'date': o.order_date.isoformat(),
            'status': o.status,
            'payment_method': o.payment_method,
            'is_cod': o.is_cod,
            'amount_mad': o.amount_mad,
            'city': o.city
        } for o in orders]
    })


@orders_bp.route('/cod-stats', methods=['GET'])
def get_cod_stats():
    date_start = request.args.get('date_start',
        (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d'))
    date_end = request.args.get('date_end',
        datetime.now().strftime('%Y-%m-%d'))

    base = Order.query.filter(
        Order.order_date >= date_start,
        Order.order_date <= date_end,
        Order.is_cod == True
    )
    total = base.count()
    confirmes = base.filter(Order.status == 'completed').count()
    en_attente = base.filter(Order.status == 'pending').count()
    annules = base.filter(Order.status == 'cancelled').count()
    rembourses = base.filter(Order.status == 'refunded').count()

    return jsonify({
        'success': True,
        'data': {
            'total_cod': total,
            'confirmes': confirmes,
            'en_attente': en_attente,
            'annules': annules,
            'rembourses': rembourses,
            'taux_confirmation': round(confirmes / total * 100, 2) if total > 0 else 0,
            'taux_annulation': round(annules / total * 100, 2) if total > 0 else 0
        }
    })


@orders_bp.route('/par-ville', methods=['GET'])
def get_orders_par_ville():
    result = db.session.query(
        Order.city,
        func.count(Order.id).label('commandes'),
        func.sum(Order.amount_mad).label('revenue')
    ).group_by(Order.city).order_by(
        func.sum(Order.amount_mad).desc()
    ).all()

    return jsonify({
        'success': True,
        'data': [{
            'ville': row.city,
            'commandes': row.commandes,
            'revenue_mad': round(row.revenue or 0, 2)
        } for row in result]
    })