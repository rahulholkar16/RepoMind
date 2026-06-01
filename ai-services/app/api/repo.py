from fastapi import APIRouter;
from app.schemas.repo import RepoRequest;
from app.github.repo_service import clone_repo;
from app.github.file_loader import load_repo;

router = APIRouter(prefix="/repositiory", tags=["Repository"]);

@router.post("/clone")
async def clone (data: RepoRequest):
    path = clone_repo(data.repo_url);
    return {
        "success": True,
        "path": path
    }

@router.post("/load")
async def load (data: RepoRequest):
    repo_path = clone_repo(data.repo_url);
    documents = load_repo(repo_path);

    return {
        "total_document": len(documents)
    }


