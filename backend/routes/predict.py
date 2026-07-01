from flask import Blueprint, request, jsonify
from models.predictor import PredictorModel

bp = Blueprint('predict', __name__, url_prefix='/api')
predictor = PredictorModel()

@bp.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        features = data.get('data', [])
        
        if not features:
            return jsonify({'error': 'Data required'}), 400
        
        prediction = predictor.predict(features)
        
        return jsonify({
            'input': features,
            'prediction': prediction,
            'status': 'success'
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500