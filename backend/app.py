from flask import Flask
from flask_cors import CORS
from models.database import db
from config import Config
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    db.init_app(app)
    CORS(app, origins=['http://localhost:4200'])
    
    from api.overview import overview_bp
    from api.campaigns import campaigns_bp
    from api.orders import orders_bp
    from api.products import products_bp
    from api.customers import customers_bp
    from api.insights import insights_bp
    
    app.register_blueprint(overview_bp, url_prefix='/api/overview')
    app.register_blueprint(campaigns_bp, url_prefix='/api/campaigns')
    app.register_blueprint(orders_bp, url_prefix='/api/orders')
    app.register_blueprint(products_bp, url_prefix='/api/products')
    app.register_blueprint(customers_bp, url_prefix='/api/customers')
    app.register_blueprint(insights_bp, url_prefix='/api/insights')
    
    with app.app_context():
        db.create_all()
        print("✅ Base de données initialisée")
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000, host='0.0.0.0')