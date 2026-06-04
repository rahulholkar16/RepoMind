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

@tool
def read_file(repo_path: str, file_path: str) -> str:
    """
    Read file content.
    Useful for understanding implementation details.
    """

    file = Path(repo_path) / file_path

    if not file.exists():
        return f"File not found: {file_path}"

    if not file.is_file():
        return f"Not a file: {file_path}"

    try:
        content = file.read_text(
            encoding="utf-8",
            errors="ignore"
        )

        return content

    except Exception as e:
        return f"Error reading file: {str(e)}"
    

@tool
def search_code( repo_path: str, query: str) -> list[str]:
    """
    Search inside repository code.
    Useful for finding sessions,
    authentication, database queries,
    API handlers, etc.
    """

    repo = Path(repo_path)

    matches = []

    query = query.lower()

    for path in repo.rglob("*"):

        if any(part in IGNORE_DIRS for part in path.parts):
            continue

        if not path.is_file():
            continue

        try:
            content = path.read_text(
                encoding="utf-8",
                errors="ignore"
            ).lower()

            if query in content:
                matches.append(str(path.relative_to(repo)))
        except:
            continue

    return matches[:20]