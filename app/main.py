from fastapi import FastAPI
from app.api.chat import router

app = FastAPI()
app.include_router(router)

@app.get("/")
def health():
    return {"status": "Floating Flavors AI is running"}
