from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

# Import routes
from routes import chat, classify, predict, analyze, recommend, forecast, anomaly, images

# Register blueprints
app.register_blueprint(chat.bp)
app.register_blueprint(classify.bp)
app.register_blueprint(predict.bp)
app.register_blueprint(analyze.bp)
app.register_blueprint(recommend.bp)
app.register_blueprint(forecast.bp)
app.register_blueprint(anomaly.bp)
app.register_blueprint(images.bp)

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'healthy',
        'service': 'MindForge API',
        'version': '1.0.0'
    }), 200

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)