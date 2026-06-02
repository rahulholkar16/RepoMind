from fastapi import APIRouter;
from app.schemas.repo import RepoRequest;
from app.github.repo_service import clone_repo;
from app.github.file_loader import load_repo;
from app.rag.chunker import split_document;
from app.rag.vector_store import index_chunks;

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

@router.post("/index")
async def index_repo(data: RepoRequest):
    repo_path = clone_repo(data.repo_url);
    documents = load_repo(repo_path);

    chunks = split_document(documents);
    totalVectors = index_chunks(chunks)

    return {
        "indexed_chunks": totalVectors
    }


