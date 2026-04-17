from fastapi import FastAPI
from pydantic import BaseModel
from app.agent.agent import run_agent
from app.rag.ingest import ingest_documents

app = FastAPI()


class Query(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "AI Learning Companion API is running"}


@app.post("/ask")
def ask(query: Query):
    response = run_agent(query.question)
    return {"response": response}


@app.post("/ingest")
def ingest():
    msg = ingest_documents("../data/sample.txt")
    return {"message": msg}