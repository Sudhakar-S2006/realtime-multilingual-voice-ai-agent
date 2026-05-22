from fastapi import FastAPI

app = FastAPI(title="Voice AI Appointment Agent")

@app.get("/")
async def root():
    return {"message": "Voice AI Agent Running"}
