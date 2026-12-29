"""Topic 57. Start it with:  fastapi dev apps/server.py
Then open http://127.0.0.1:8000/docs"""
from fastapi import FastAPI
from pydantic import BaseModel
from brain import ask

app = FastAPI()

class Request(BaseModel):
    text: str

@app.post("/summary")
def summary(req: Request):
    answer = ask(f"One sentence: {req.text}")
    return {"summary": answer}
