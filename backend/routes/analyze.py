from flask import Blueprint, request, jsonify
from models.analyzer import AnalyzerModel

bp = Blueprint('analyze', __name__, url_prefix='/api')
analyzer = AnalyzerModel()

@bp.route('/analyze', methods=['POST'])
def analyze():
    try:
        data = request.get_json()
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'Text required'}), 400
        
        analysis = analyzer.analyze_sentiment(text)
        
        return jsonify({
            'text': text,
            'sentiment': analysis,
            'status': 'success'
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500