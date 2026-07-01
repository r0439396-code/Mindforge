class ChatbotModel:
    def __init__(self):
        self.name = "MindForge Chatbot"
    
    def generate_response(self, message):
        responses = {
            'hello': 'Hi there! How can I help you?',
            'hi': 'Hello! What can I do for you?',
            'help': 'I can help you with various AI tasks. Try asking me anything!',
            'default': f'You said: {message}. I\'m learning how to respond better!'
        }
        
        message_lower = message.lower().strip()
        return responses.get(message_lower, responses['default'])