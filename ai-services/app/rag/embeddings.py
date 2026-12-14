import asyncio
import logging
import os

from fastembed import TextEmbedding

logger = logging.getLogger(__name__)

MODEL_NAME = "BAAI/bge-base-en-v1.5"
EMBED_BATCH_SIZE = 16

QUERY_PREFIX = "Represent this sentence for searching relevant passages: "

class LocalEmbeddings:

    def __init__(self) -> None:
        logger.info("Loading local embedding model: %s", MODEL_NAME)
        self._model = TextEmbedding(
            model_name=MODEL_NAME,
            threads=int(os.getenv("EMBED_THREADS", "2")),
        )
        
        self._lock = asyncio.Lock()

    def _embed(self, texts: list[str]) -> list[list[float]]:
        return [
            vec.tolist()
            for vec in self._model.embed(texts, batch_size=EMBED_BATCH_SIZE)
        ]

    async def aembed_documents(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        async with self._lock:
            
            return await asyncio.to_thread(self._embed, texts)

    async def aembed_query(self, text: str) -> list[float]:
        async with self._lock:
            vectors = await asyncio.to_thread(self._embed, [QUERY_PREFIX + text])
        return vectors[0]

_embeddings: LocalEmbeddings | None = None

def get_embeddings() -> LocalEmbeddings:
    global _embeddings
    if _embeddings is None:
        _embeddings = LocalEmbeddings()
    return _embeddings
