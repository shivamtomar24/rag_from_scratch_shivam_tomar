from __future__ import annotations
"""OpenAI-compatible embedding client, with no model name baked into source."""
import os
import numpy as np
from dotenv import load_dotenv
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from openai import OpenAI

def client_from_env() -> OpenAI:
    load_dotenv()
    key = os.getenv("OPENAI_API_KEY")
    if not key or key == "replace_me":
        raise RuntimeError("Set OPENAI_API_KEY in .env")
    from openai import OpenAI
    return OpenAI(api_key=key, base_url=os.getenv("OPENAI_BASE_URL") or None)

def embed_texts(texts: list[str], client: OpenAI | None = None) -> np.ndarray:
    load_dotenv()
    model = os.getenv("EMBEDDING_MODEL")
    if not model or model.startswith("replace_"):
        raise RuntimeError("Set EMBEDDING_MODEL in .env")
    if not texts:
        raise ValueError("No texts to embed")
    api = client or client_from_env()
    response = api.embeddings.create(model=model, input=texts)
    ordered = sorted(response.data, key=lambda item: item.index)
    if len(ordered) != len(texts):
        raise RuntimeError("Embedding API returned an unexpected vector count")
    vectors = np.asarray([item.embedding for item in ordered], dtype=np.float64)
    if vectors.ndim != 2 or not np.all(np.isfinite(vectors)):
        raise ValueError("Invalid embedding vectors")
    return vectors
