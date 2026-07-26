from fastapi import FastAPI
from pydantic import BaseModel
from chatbot import get_chatbot_response

app = FastAPI(
    title="Hoku Health Care AI Chatbot",
    description="Simple AI Health Assistant",
    version="1.0"
)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "message": "Welcome to Hoku Health Care AI Chatbot"
    }


@app.post("/chat")
def chat(request: ChatRequest):

    reply = get_chatbot_response(request.message)

    return {
        "user_message": request.message,
        "bot_reply": reply
    }