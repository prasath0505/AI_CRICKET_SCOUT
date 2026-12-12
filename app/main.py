from fastapi import FastAPI

app = FastAPI(
    title="CricScout AI",
    description="Agentic Cricket Scouting Platform",
    version="0.1.0"
)


@app.get("/")
def home():
    return {"message": "Welcome to CricScout AI"}


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "CricScout AI"
    }