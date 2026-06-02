from fastapi import FastAPI;
from app.api.chat import router as ChatRouter;
from app.api.repo import router as CloneRouter;
from app.api.ask import router as AskRouter;

app = FastAPI();

app.include_router(ChatRouter);
app.include_router(CloneRouter);
app.include_router(AskRouter);
@app.get("/")
def main ():
    return { "msg": "ok" }