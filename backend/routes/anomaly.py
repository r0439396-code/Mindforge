from flask import Blueprint, request, jsonify
from models.anomaly_detector import AnomalyDetector

bp = Blueprint('anomaly', __name__, url_prefix='/api')
detector = AnomalyDetector()

@bp.route('/detect-anomaly', methods=['POST'])
def detect_anomaly():
    try:
        data = request.get_json()
        features = data.get('data', [])
        
        if not features:
            return jsonify({'error': 'Data required'}), 400
        
        anomalies = detector.detect(features)
        
        return jsonify({
            'input': features,
            'anomalies': anomalies,
            'status': 'success'
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500