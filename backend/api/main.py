from fastapi import FastAPI
from backend.config.settings import settings

app = FastAPI(
    title="NITRAI API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "project": "NITRAI",
        "llm": settings.LLM_MODEL,
        "embedding": settings.EMBEDDING_MODEL,
        "website": settings.BASE_URL
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }