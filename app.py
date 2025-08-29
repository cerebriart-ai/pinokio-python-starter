from fastapi import FastAPI
import os

app = FastAPI(title="Pinokio Python Starter")

@app.get("/")
def root():
    return {"ok": True, "message": "Pinokio + Python is running."}

@app.get("/hello")
def hello(name: str = "Mate"):
    return {"hello": name}
