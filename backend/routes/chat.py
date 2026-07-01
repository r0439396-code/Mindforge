from flask import Blueprint, request, jsonify
from models.chatbot import ChatbotModel

bp = Blueprint('chat', __name__, url_prefix='/api')
chatbot = ChatbotModel()

@bp.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        message = data.get('message', '')
        
        if not message:
            return jsonify({'error': 'Message required'}), 400
        
        response = chatbot.generate_response(message)
        
        return jsonify({
            'message': message,
            'response': response,
            'status': 'success'
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500