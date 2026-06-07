from fastapi import APIRouter
from app.schemas.agent import AgentRequest
from app.github.getRepo import set_repository
from app.services.llm import agent;

router = APIRouter();

@router.post("/agent/chat")
async def agent_chat(request: AgentRequest):
    set_repository(request.repo_url);

    response = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": request.question
            }
        ]
    })

    return {
        "answer": response["messages"][-1].content
    }
