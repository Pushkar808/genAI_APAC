from fastapi import FastAPI
from pydantic import BaseModel
from app.agents.root_agent import root_agent

app = FastAPI()

class ChatRequest(BaseModel):
    query: str

@app.post("/chat")
def chat(request: ChatRequest):
    try:
        response = root_agent.run(request.query)

        return {
            "status": "success",
            "response": response
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }