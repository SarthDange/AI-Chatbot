from flask import Blueprint, render_template, request, jsonify
from services.chatbot_service import get_response

chat_bp = Blueprint('chat', __name__)

@chat_bp.route('/')
def home():
    return render_template('index.html')

@chat_bp.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get("message")
    bot_response = get_response(user_input)
    return jsonify({"response": bot_response})