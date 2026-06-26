from flask import Blueprint, jsonify, request
from models.database import db, Campaign
from sqlalchemy import func
from datetime import datetime, timedelta

campaigns_bp = Blueprint('campaigns', __name__)

@campaigns_bp.route('/', methods=['GET'])
def get_campaigns():
    date_start = request.args.get('date_start',
        (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d'))
    date_end = request.args.get('date_end',
        datetime.now().strftime('%Y-%m-%d'))
    source = request.args.get('source', 'all')

    query = Campaign.query.filter(
        Campaign.date >= date_start,
        Campaign.date <= date_end
    )
    if source != 'all':
        query = query.filter(Campaign.source == source)

    campaigns = query.order_by(Campaign.date.desc()).all()

    return jsonify({
        'success': True,
        'count': len(campaigns),
        'data': [{
            'id': c.id,
            'source': c.source,
            'campaign_name': c.campaign_name,
            'date': c.date.isoformat(),
            'spend_mad': c.spend_mad,
            'impressions': c.impressions,
            'clicks': c.clicks,
            'leads': c.leads,
            'purchases': c.purchases,
            'revenue_mad': c.revenue_mad,
            'roas': c.roas,
            'cpl_mad': c.cpl_mad,
            'ctr': c.ctr
        } for c in campaigns]
    })


@campaigns_bp.route('/summary', methods=['GET'])
def get_summary():
    date_start = request.args.get('date_start',
        (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d'))
    date_end = request.args.get('date_end',
        datetime.now().strftime('%Y-%m-%d'))
    source = request.args.get('source', 'all')

    query = Campaign.query.filter(
        Campaign.date >= date_start,
        Campaign.date <= date_end
    )
    if source != 'all':
        query = query.filter(Campaign.source == source)

    s = query.with_entities(
        func.sum(Campaign.spend_mad).label('spend'),
        func.sum(Campaign.impressions).label('impressions'),
        func.sum(Campaign.clicks).label('clicks'),
        func.sum(Campaign.leads).label('leads'),
        func.sum(Campaign.purchases).label('purchases'),
        func.sum(Campaign.revenue_mad).label('revenue'),
        func.avg(Campaign.roas).label('roas'),
        func.avg(Campaign.cpl_mad).label('cpl')
    ).first()

    return jsonify({
        'success': True,
        'data': {
            'total_spend_mad': round(s.spend or 0, 2),
            'total_impressions': int(s.impressions or 0),
            'total_clicks': int(s.clicks or 0),
            'total_leads': int(s.leads or 0),
            'total_purchases': int(s.purchases or 0),
            'total_revenue_mad': round(s.revenue or 0, 2),
            'avg_roas': round(s.roas or 0, 2),
            'avg_cpl_mad': round(s.cpl or 0, 2)
        }
    })