from fastapi import FastAPI;
from app.api.chat import router as ChatRouter;
from app.api.repo import router as CloneRouter;

app = FastAPI();

app.include_router(ChatRouter);
app.include_router(CloneRouter);
@app.get("/")
def main ():
    return { "msg": "ok" }