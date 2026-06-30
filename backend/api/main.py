from fastapi import FastAPI

app = FastAPI(
    title="NITRAI API",
    description="AI-Powered Academic Assistant for NIT Rourkela",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "project": "NITRAI",
        "message": "Welcome to NITRAI API 🚀",
        "version": "1.0.0"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "NITRAI Backend"
    }