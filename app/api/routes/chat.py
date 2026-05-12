from fastapi import APIRouter
from pydantic import BaseModel
import uuid
from app.graph.workflow import graph


router = APIRouter()


class ChatRequest(BaseModel):
    message: str


@router.post("/chat")
async def chat(request: ChatRequest):

    result = graph.invoke({
        "conversation_id": str(uuid.uuid4()),

        "user_query": request.message,

        "intent": "",

        "requires_tools": False,

        "selected_tools": [],

        "tool_results": {},

        "execution_errors": [],

        "reasoning_output": "",

        "final_response": ""
    })

    return result["final_response"]