from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from detector import analyze_message

app = FastAPI(
    title="Scam Shield AI",
    description="AI-powered Scam Detection Platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class MessageRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {
        "message": "Welcome to Scam Shield AI",
        "status": "Backend is running successfully"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/analyze")
def analyze(request: MessageRequest):
    return analyze_message(request.message)