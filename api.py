import sys
sys.path.append(".")

from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

from agent.agent_runner import build_agent

app = FastAPI(title="Chat With Your Context")

# Build agent once when server starts
run_agent = build_agent()

class QueryRequest(BaseModel):
    message: str

class QueryResponse(BaseModel):
    response: str

@app.post("/chat", response_model=QueryResponse)
def chat(request: QueryRequest):
    response = run_agent(request.message)
    return QueryResponse(response=response)

@app.get("/health")
def health():
    return {"status": "ok"}