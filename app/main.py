from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Kubernetes CI/CD Deployment Platform"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }