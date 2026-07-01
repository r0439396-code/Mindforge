from flask import Blueprint, request, jsonify
from models.recommender import RecommenderModel

bp = Blueprint('recommend', __name__, url_prefix='/api')
recommender = RecommenderModel()

@bp.route('/recommend', methods=['POST'])
def recommend():
    try:
        data = request.get_json()
        user_id = data.get('user_id')
        preferences = data.get('preferences', [])
        
        if not user_id:
            return jsonify({'error': 'User ID required'}), 400
        
        recommendations = recommender.get_recommendations(user_id, preferences)
        
        return jsonify({
            'user_id': user_id,
            'recommendations': recommendations,
            'status': 'success'
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500