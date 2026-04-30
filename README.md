# AI-Chatbot
## 🤖 AI College Chatbot (Flask + Gemini)

A simple AI-powered chatbot built using Flask and Google Gemini API.  
This project is designed as a beginner-friendly AI web app with a clean structure and conversational memory.

---

## 🚀 Features

- 💬 Chat interface using Flask (backend + frontend)
- 🧠 AI responses powered by Gemini API
- 🗂️ Structured project (routes, services, templates)
- 🔐 Secure API key using `.env`
- 🎨 Simple and clean UI with CSS
- 🧾 Conversation memory (basic)

---

## 📁 Project Structure

```
AI-Chatbot/
│── app.py
│── .env
│── requirements.txt
│
├── services/
│   ├── __init__.py
│   └── chatbot_service.py
│
├── routes/
│   ├── __init__.py
│   └── chat_routes.py
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

---

## ⚙️ Installation

### 1. Clone the repository
```
git clone https://github.com/your-username/AI-Chatbot.git
cd AI-Chatbot
```

### 2. Create virtual environment
```
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the root directory:

```
GEMINI_API_KEY=your_api_key_here
```

---

## ▶️ Run the Application

```
python app.py
```

Open in browser:
```
http://127.0.0.1:5000/
```

---

## 🧠 How It Works

- Flask handles routing and API endpoints  
- Frontend sends user input using Fetch API  
- Backend processes input using Gemini model  
- Response is returned and displayed in chat UI  
- Conversation history is stored in memory  

---

## 🔥 Future Improvements

- Add user session-based memory  
- Upload PDF and chat with notes  
- Voice input/output  
- Better UI (animations, typing effect)  
- Deploy on cloud (Render / Railway)  

---

## ⚠️ Notes

- Do NOT commit `.env` file (add it to `.gitignore`)  
- Ensure correct API key is set  
- If import errors occur, check `__init__.py` files  

---

## 🙌 Author

Built by a first-year AI enthusiast 🚀  
Learning AI, Python, and Web Development  

---

## ⭐ If you like this project

Give it a star on GitHub and keep building!