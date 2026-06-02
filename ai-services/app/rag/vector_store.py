from langchain_chroma import Chroma;
from app.rag.embeddings import embeddings;

def get_vector_store():
    return Chroma(
        collection_name="github_repo",
        embedding_function=embeddings,
        persist_directory="./chroma_db"
    )

def index_chunks(chunks):
    vector_store = Chroma(
        collection_name="github_repo",
        embedding_function=embeddings,
        persist_directory="./chroma_db"
    )
    print(
        "Index DB:",
        vector_store._collection_name
    )
    vector_store.add_documents(chunks)
    return len(chunks);