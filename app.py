from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "T6 Deployment API is working"}

@app.get("/status")
def status():
    return {"status": "success"}