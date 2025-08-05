# main.py
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Literal

from aiagent import get_response_from_ai_agent  # You must define this function in aiagent.py or similar

# Step 1: Pydantic Models
class Message(BaseModel):
    role: Literal["user", "assistant", "system"]
    content: str

class RequestState(BaseModel):
    model_name: str
    model_provider: str
    system_prompt: str
    messages: List[Message]
    allow_search: bool

# Step 2: Setup FastAPI
app = FastAPI(title="LangGraph AI Agent")

ALLOWED_MODELS_NAMES = [
    "llama3-70b-8192",
    "mixtral-8x7b-32768",
    "llama-3.3-70b-versatile",
    "gpt_4o-mini"
]

@app.post("/chat")
def chat_endpoint(request: RequestState):
    if request.model_name not in ALLOWED_MODELS_NAMES:
        return {"error": "Invalid model name. Kindly select a valid model"}

    # Convert Message objects to dictionaries (if needed)
    messages = [msg.dict() for msg in request.messages]

    # Call your AI agent logic
    response = get_response_from_ai_agent(
        llm_id=request.model_name,
        query=messages,
        allow_search=request.allow_search,
        system_prompt=request.system_prompt,
        provider=request.model_provider
    )

    return {"response": response}

# Step 3: Run the app
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend:app", host="127.0.0.1", port=9999, reload=True)

