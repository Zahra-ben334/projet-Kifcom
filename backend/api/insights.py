from flask import Blueprint, jsonify

insights_bp = Blueprint('insights', __name__)

@insights_bp.route('/', methods=['GET'])
def get_insights():
    return jsonify({'success': True, 'message': 'Insights OK'})