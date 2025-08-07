from fastapi import FastAPI
from src.routes import upload, streams, alerts, results

app = FastAPI(title="Video Management System ")

app.include_router(upload.router, prefix="/api")
app.include_router(streams.router, prefix="/api")
app.include_router(alerts.router, prefix="/api")
app.include_router(results.router, prefix="/api")

@app.get("/")
def home():
    return {"message": "VMS backend is running!"}