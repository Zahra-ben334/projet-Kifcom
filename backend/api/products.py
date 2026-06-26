from flask import Blueprint, jsonify, request
from models.database import db, Product

products_bp = Blueprint('products', __name__)

@products_bp.route('/', methods=['GET'])
def get_products():
    products = Product.query.order_by(
        Product.total_revenue_mad.desc()
    ).all()

    return jsonify({
        'success': True,
        'count': len(products),
        'data': [{
            'id': p.id,
            'source': p.source,
            'name': p.name,
            'category': p.category,
            'price_mad': p.price_mad,
            'stock': p.stock,
            'total_sold': p.total_sold,
            'total_revenue_mad': p.total_revenue_mad,
            'return_count': p.return_count,
            'stock_faible': p.stock < 10
        } for p in products]
    })


@products_bp.route('/top', methods=['GET'])
def get_top_products():
    limit = int(request.args.get('limit', 5))

    products = Product.query.order_by(
        Product.total_revenue_mad.desc()
    ).limit(limit).all()

    return jsonify({
        'success': True,
        'data': [{
            'name': p.name,
            'revenue_mad': p.total_revenue_mad,
            'total_sold': p.total_sold,
            'price_mad': p.price_mad
        } for p in products]
    })