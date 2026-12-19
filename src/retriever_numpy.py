"""Cosine retrieval using only NumPy arrays."""
import numpy as np
from src.models import Chunk, Hit

def cosine_scores(matrix: np.ndarray, query: np.ndarray) -> np.ndarray:
    matrix = np.asarray(matrix, dtype=np.float64)
    query = np.asarray(query, dtype=np.float64)
    if matrix.ndim != 2 or query.ndim != 1 or matrix.shape[1] != query.shape[0]:
        raise ValueError("Embedding dimension mismatch")
    norms = np.linalg.norm(matrix, axis=1) * np.linalg.norm(query)
    return np.divide(matrix @ query, norms, out=np.zeros(matrix.shape[0]), where=norms > 0)

class NumpyRetriever:
    def __init__(self, chunks: list[Chunk], vectors: np.ndarray):
        if not chunks or len(chunks) != len(vectors):
            raise ValueError("Chunks and vectors must be nonempty and aligned")
        self.chunks = chunks
        self.vectors = np.asarray(vectors, dtype=np.float64)

    def query(self, vector: np.ndarray, top_k: int = 5, category: str | None = None) -> list[Hit]:
        if top_k < 1:
            raise ValueError("top_k must be positive")
        scores = cosine_scores(self.vectors, vector)
        eligible = [i for i, chunk in enumerate(self.chunks)
                    if category is None or chunk.category == category]
        ranked = sorted(eligible, key=lambda i: (-scores[i], i))[:top_k]
        return [Hit(chunk=self.chunks[i], score=float(scores[i])) for i in ranked]
