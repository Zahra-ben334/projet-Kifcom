import os
from dotenv import load_dotenv

load_dotenv()  # charge le fichier .env

class Config:
    # Base de données
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Flask
    SECRET_KEY = os.getenv('FLASK_SECRET_KEY')
    
    # Meta Ads
    META_APP_ID = os.getenv('META_APP_ID')
    META_APP_SECRET = os.getenv('META_APP_SECRET')
    META_ACCESS_TOKEN = os.getenv('META_ACCESS_TOKEN')
    META_AD_ACCOUNT_ID = os.getenv('META_AD_ACCOUNT_ID')
    
    # GA4
    GA4_PROPERTY_ID = os.getenv('GA4_PROPERTY_ID')
    GA4_CREDENTIALS_PATH = os.getenv('GA4_CREDENTIALS_PATH')
    
    # Shopify
    SHOPIFY_SHOP_URL = os.getenv('SHOPIFY_SHOP_URL')
    SHOPIFY_ACCESS_TOKEN = os.getenv('SHOPIFY_ACCESS_TOKEN')
    
    # WooCommerce
    WC_URL = os.getenv('WC_URL')
    WC_CONSUMER_KEY = os.getenv('WC_CONSUMER_KEY')
    WC_CONSUMER_SECRET = os.getenv('WC_CONSUMER_SECRET')
    
    # OpenAI
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
    
    # MAD conversion (à mettre à jour manuellement ou via API)
    USD_TO_MAD = 10.05
    EUR_TO_MAD = 10.90