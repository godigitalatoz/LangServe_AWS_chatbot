# server.py
from fastapi import FastAPI
from langserve import add_routes
from langchain_aws.chat_models import ChatBedrock
import boto3
from pydantic import BaseModel

# Create FastAPI app
app = FastAPI(title="LangServe + Bedrock Chatbot")

# Bedrock client
bedrock = boto3.client("bedrock-runtime", region_name="us-west-2")
chat = ChatBedrock(model_id="amazon.titan-text-lite-v1", client=bedrock)

# 1️⃣ LangServe route (for Streamlit frontend)
add_routes(app, chat, path="/chat")

# 2️⃣ Simple wrapper route (for Swagger docs)
class ChatInput(BaseModel):
    input: str

@app.post("/chat/invoke-simple")
def chat_simple(payload: ChatInput):
    """Simple route for testing in Swagger UI"""
    result = chat.predict(payload.input)
    return {"output": result}

# Run with: uvicorn server:app --reload
