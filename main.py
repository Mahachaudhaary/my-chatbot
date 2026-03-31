from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load the .env file so we can use the API key
load_dotenv()

# Create the app
app = FastAPI()

# Connect to OpenAI using your API key
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# This defines what the user sends to us
class Message(BaseModel):
    text: str

# This is the home page — just to check app is running
@app.get("/")
def home():
    return {"message": "Chatbot is running!"}

# This is the chat endpoint — user sends a message, AI replies
@app.post("/chat")
def chat(msg: Message):
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": msg.text}]
    )
    return {"reply": response.choices[0].message.content}