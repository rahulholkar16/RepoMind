from pydantic import BaseModel

class AgentRequest(BaseModel):
    repo_url: str
    question: str
    session_id: str