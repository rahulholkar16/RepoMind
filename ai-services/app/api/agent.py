from fastapi import APIRouter, HTTPException
from app.schemas.agent import AgentRequest
from app.github.getRepo import set_repository
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
import app.state as state

router = APIRouter();

def fix_messages(messages: list) -> list:
    """
    Empty tool messages remove karo — Groq crash karta hai inpe.
    """
    fixed = []
    for msg in messages:
        # ToolMessage empty hai toh fix karo
        if isinstance(msg, ToolMessage):
            if not msg.content or msg.content.strip() == "":
                msg.content = "No results found."  # ✅ Empty nahi
        
        # AIMessage mein empty content fix karo
        if isinstance(msg, AIMessage):
            if not msg.content and not msg.tool_calls:
                continue  # Skip karo
        
        fixed.append(msg)
    return fixed

@router.post("/agent/chat")
async def agent_chat(request: AgentRequest):
    try:
        set_repository(request.repo_url);
        session_id = request.session_id or request.repo_url
        config = {"configurable": {"thread_id": session_id}}
        input_messages = fix_messages([
            HumanMessage(content=request.question)
        ])
        response = await state.agent.ainvoke({
            "messages": input_messages
        }, config=config)

        # snapshot = await memory.aget(config)
        all_messages = fix_messages(response["messages"])
        answer = all_messages[-1].content
        return {
            "answer": answer,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
