

from fastapi import FastAPI
from app.routers import student

app = FastAPI()

@app.get("/")
def home():
    return { "message":"student management api is running"}



app.include_router(student.router)