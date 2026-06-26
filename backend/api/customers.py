from flask import Blueprint, jsonify, request
from models.database import db, Customer
from sqlalchemy import func

customers_bp = Blueprint('customers', __name__)

@customers_bp.route('/', methods=['GET'])
def get_customers():
    customers = Customer.query.order_by(
        Customer.total_spent_mad.desc()
    ).limit(100).all()

    return jsonify({
        'success': True,
        'count': len(customers),
        'data': [{
            'id': c.id,
            'email': c.email,
            'city': c.city,
            'total_orders': c.total_orders,
            'total_spent_mad': c.total_spent_mad,
            'is_repeat': c.is_repeat,
            'segment': c.segment
        } for c in customers]
    })


@customers_bp.route('/segments', methods=['GET'])
def get_segments():
    result = db.session.query(
        Customer.segment,
        func.count(Customer.id).label('count'),
        func.sum(Customer.total_spent_mad).label('revenue')
    ).group_by(Customer.segment).all()

    return jsonify({
        'success': True,
        'data': [{
            'segment': row.segment or 'Non défini',
            'count': row.count,
            'revenue_mad': round(row.revenue or 0, 2)
        } for row in result]
    })