from pathlib import Path;
from langchain.tools import tool;

# list directory tool

IGNORE_DIRS = {
    ".git",
    "node_modules",
    ".next",
    "dist",
    "build",
    "__pycache__",
    ".venv",
}

@tool
def list_directory (repo_path: str):
    """
    List repository files.
    Useful for understanding project structure before reading files.
    """
    repo = Path(repo_path)
    result = []
    for path in repo.rglob("*"):
        if any(part in IGNORE_DIRS for part in path.parts):
            continue
        if path.is_file():
            result.append(str(path.relative_to(repo)))
    
    return sorted(result)[:500]

@tool
def search_file(repo_path: str, query: str) -> list[str]:
    """
    Search for files whose names match a query.

    Useful for finding authentication,
    database, API, middleware, and config files.
    """

    repo = Path(repo_path)
    matches = []
    query = query.lower()

    for file in repo.rglob("*"):
        if any(part in IGNORE_DIRS for part in file.parts):
            continue

        if not file.is_file():
            continue
        
        filename = file.name.lower()
        if query in filename:
            matches.append(
                str(file.relative_to(repo))
            )

    return sorted(matches)[:20]