from fastapi import FastAPI

app = FastAPI(
    title="Sanad API",
    description="Taobao and 1688 Product Search API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "status": "online",
        "message": "Sanad API is running",
        "platforms": ["Taobao", "1688"]
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
