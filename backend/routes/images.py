from flask import Blueprint, request, jsonify
from models.image_analyzer import ImageAnalyzer

bp = Blueprint('images', __name__, url_prefix='/api')
analyzer = ImageAnalyzer()

@bp.route('/image-analysis', methods=['POST'])
def image_analysis():
    try:
        data = request.get_json()
        image_url = data.get('image_url')
        
        if not image_url:
            return jsonify({'error': 'Image URL required'}), 400
        
        analysis = analyzer.analyze(image_url)
        
        return jsonify({
            'image_url': image_url,
            'analysis': analysis,
            'status': 'success'
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500