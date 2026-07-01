from flask import Blueprint, request, jsonify
from models.classifier import ClassifierModel

bp = Blueprint('classify', __name__, url_prefix='/api')
classifier = ClassifierModel()

@bp.route('/classify', methods=['POST'])
def classify():
    try:
        data = request.get_json()
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'Text required'}), 400
        
        prediction = classifier.classify(text)
        
        return jsonify({
            'text': text,
            'classification': prediction,
            'status': 'success'
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500