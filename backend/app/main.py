from fastapi import FastAPI

app = FastAPI(title="DeepFake Detection API")

@app.get("/health")
def health():
    return {"status": "ok"}