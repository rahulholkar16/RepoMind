from fastapi import FastAPI;
from app.api.chat import router as ChatRouter;
from app.api.repo import router as CloneRouter;
from app.api.ask import router as AskRouter;
from app.api.analyzer import router as TechStackRouter;

app = FastAPI();

app.include_router(ChatRouter);
app.include_router(CloneRouter);
app.include_router(AskRouter);
app.include_router(TechStackRouter);
@app.get("/")
def main ():
    return { "msg": "ok" }