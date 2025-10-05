# 🤖 LangServe + AWS Bedrock Chatbot

A simple chatbot app built with **FastAPI**, **LangServe**, and **Streamlit**, using **Amazon Bedrock** models for natural language generation.

---

## 🚀 Features

- 🧠 Backend powered by **AWS Bedrock** (`amazon.titan-text-lite-v1`)
- ⚡ **LangServe** integration for easy model routing
- 🖥️ **Streamlit** web UI for chatting
- 🔁 Real-time interaction between frontend and backend via REST API

---

## 🧱 Project Structure

LangServe_AWS_chatbot/
│
├── server.py # FastAPI backend with LangServe + Bedrock
├── app.py # Streamlit frontend (chat interface)
├── requirements.txt # Dependencies
└── README.md # Documentation

2️⃣ Create and Activate Virtual Environment
python -m venv .venv
.venv\Scripts\activate     # On Windows
# or
source .venv/bin/activate  # On Mac/Linux

3️⃣ Install Dependencies
pip install -r requirements.txt

🔐 AWS Configuration

Before running, ensure your AWS credentials are set up to access Bedrock.

You can set them via:

aws configure


Or create a .env file:

AWS_ACCESS_KEY_ID=your-access-key
AWS_SECRET_ACCESS_KEY=your-secret-key
AWS_DEFAULT_REGION=us-west-2

🧩 Run the Backend (FastAPI)

Start the API server:

uvicorn server:app --reload


Server will run at → http://127.0.0.1:8000

Swagger UI: http://127.0.0.1:8000/docs

ReDoc: http://127.0.0.1:8000/redoc

💻 Run the Frontend (Streamlit)

In another terminal window (keep FastAPI running):

streamlit run app.py


Then open:
👉 http://localhost:8501

🧠 How It Works

The Streamlit app (app.py) collects user prompts and sends them to the FastAPI backend.

The FastAPI server (server.py) uses LangServe and ChatBedrock to call an Amazon Bedrock model.

The response is returned to Streamlit and displayed as a chatbot conversation.
