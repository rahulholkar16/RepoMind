from fastapi import APIRouter
from app.schemas.agent import AgentRequest
from app.github.getRepo import set_repository
from app.services.llm import agent;
from app.services.llm import  memory;

router = APIRouter();

@router.post("/agent/chat")
async def agent_chat(request: AgentRequest):
    set_repository(request.repo_url);
    session_id = request.session_id or request.repo_url
    config = {"configurable": {"thread_id": session_id}}
    response = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": request.question
            }
        ]
    }, config=config)

    snapshot = await memory.aget(config)

    return {
        "answer": response["messages"][-1].content,
        "snapshot": snapshot
    }
