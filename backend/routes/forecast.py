from flask import Blueprint, request, jsonify
from models.forecaster import ForecasterModel

bp = Blueprint('forecast', __name__, url_prefix='/api')
forecaster = ForecasterModel()

@bp.route('/forecast', methods=['POST'])
def forecast():
    try:
        data = request.get_json()
        time_series = data.get('data', [])
        steps = data.get('steps', 5)
        
        if not time_series:
            return jsonify({'error': 'Time series data required'}), 400
        
        forecast_result = forecaster.forecast(time_series, steps)
        
        return jsonify({
            'input': time_series,
            'forecast': forecast_result,
            'steps': steps,
            'status': 'success'
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500