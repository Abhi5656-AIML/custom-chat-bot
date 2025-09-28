from flask import Blueprint,render_template,request,jsonify
from app.utils import format_message
from app.chat import ChatManager

main=Blueprint('main',__name__)

chat_manager=ChatManager(user_id=1)

@main.route('/')
def index():
    return render_template('chat.html')

@main.route('/test')
def test():
    return render_template('base.html')

@main.route('/api/chat',methods=['POST'])
def chat():
    user_message=request.json.get('message')

    if not user_message:
        return jsonify({'error':'no message found'})
    
    ai_reponse=chat_manager.get_response(user_message)
    formatted_response=format_message(ai_reponse)
    return jsonify({'response':formatted_response})
