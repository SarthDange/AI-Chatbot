import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load env variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Configure Gemini
genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")  # updated model name

# Simple memory (list-based)
chat_history = []

def get_response(user_input):
    global chat_history

    chat = model.start_chat(history=chat_history)
    response = chat.send_message(user_input)

    # Save history
    chat_history = chat.history

    return response.text