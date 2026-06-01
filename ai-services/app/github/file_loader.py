from pathlib import Path;
from langchain_core.documents import Document;

ALLOWED_EXTENSIONS = {
    ".ts",
    ".tsx",
    ".js",
    ".jsx",
    ".py",
    ".md",
    ".yml"
}

def load_repo (repo_path: str):
    documents = [];
    repo = Path(repo_path);

    for file in repo.rglob("*"):
        if not file.is_file():
            continue

        if file.suffix not in ALLOWED_EXTENSIONS:
            continue

        try:
            content = file.read_text(encoding="utf-8", errors="ignore");
            documents.append(
                Document(
                    page_content=content,
                    metadata={
                        "source": str(file),
                        "file_name": file.name,
                        "extension": file.suffix
                    }
                )
            )
        except Exception as e:
            print(e);
    
    return documents;

