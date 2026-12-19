"""Qdrant local/server retrieval with deterministic IDs and dense+sparse RRF."""
import os
import re
import uuid
import zlib
from pathlib import Path
from qdrant_client import QdrantClient, models
from src.models import Chunk, Hit

COLLECTION = 'northstar_policies'

def connect():
    url = os.getenv('QDRANT_URL')
    return QdrantClient(url=url) if url else QdrantClient(path=os.getenv('QDRANT_PATH', './qdrant_local'))

def sparse(text: str) -> models.SparseVector:
    counts: dict[int, float] = {}
    for token in re.findall(r'[a-z0-9]+', text.lower()):
        idx = zlib.crc32(token.encode()) & 0x7fffffff
        counts[idx] = counts.get(idx, 0.0) + 1.0
    if not counts:
        return models.SparseVector(indices=[0], values=[0.0])
    ids = sorted(counts)
    return models.SparseVector(indices=ids, values=[counts[i] for i in ids])

def index(client: QdrantClient, chunks: list[Chunk], vectors, collection: str = COLLECTION) -> None:
    if not chunks:
        raise ValueError('No chunks')
    dimension = len(vectors[0])
    if not client.collection_exists(collection):
        client.create_collection(collection_name=collection,
            vectors_config={'dense': models.VectorParams(size=dimension, distance=models.Distance.COSINE)},
            sparse_vectors_config={'sparse': models.SparseVectorParams()})
    else:
        info = client.get_collection(collection)
        if info.config.params.vectors['dense'].size != dimension:
            raise ValueError('Embedding dimension changed: use a new collection name or delete the old one')
    for start in range(0, len(chunks), 64):
        batch = []
        for c, v in zip(chunks[start:start+64], vectors[start:start+64]):
            batch.append(models.PointStruct(
                id=str(uuid.uuid5(uuid.NAMESPACE_URL, f'{collection}:{c.chunk_id}')),
                vector={'dense': list(map(float, v)), 'sparse': sparse(c.text)},
                payload=c.model_dump()))
        client.upsert(collection_name=collection, points=batch, wait=True)

def retrieve(client: QdrantClient, vector, question: str, top_k: int = 5,
             category: str | None = None, hybrid: bool = True,
             collection: str = COLLECTION) -> list[Hit]:
    filt = models.Filter(must=[models.FieldCondition(key='category', match=models.MatchValue(value=category))]) if category else None
    dense = list(map(float, vector))
    if hybrid:
        response = client.query_points(collection_name=collection,
            prefetch=[models.Prefetch(query=dense, using='dense', filter=filt, limit=max(20, top_k)),
                      models.Prefetch(query=sparse(question), using='sparse', filter=filt, limit=max(20, top_k))],
            query=models.RrfQuery(rrf=models.Rrf()), limit=top_k, with_payload=True)
    else:
        response = client.query_points(collection_name=collection, query=dense,
            using='dense', query_filter=filt, limit=top_k, with_payload=True)
    return [Hit(chunk=Chunk.model_validate(point.payload), score=float(point.score)) for point in response.points]
