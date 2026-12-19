from fastapi import FastAPI
from app.api.chat import router as chat_router


app = FastAPI(
    title="CricScout AI",
    description="Agentic Cricket Scouting Platform",
    version="0.1.0"
)

app.include_router(chat_router)


@app.get("/")
def home():
    return {"message": "Welcome to CricScout AI"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}