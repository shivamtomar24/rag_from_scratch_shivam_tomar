import numpy as np
import pytest
from src.ingest import load_documents, chunk_documents
from src.models import Answer, Citation, Hit
from src.retriever_numpy import cosine_scores, NumpyRetriever
from src.generate import validate_answer

def test_documents_and_chunking():
    docs = load_documents("data/raw")
    assert len(docs) == 7
    assert all(d.doc_id and d.category and d.effective_date for d in docs)
    for strategy in ("fixed", "section"):
        chunks = chunk_documents(docs, strategy=strategy, size=500, overlap=50)
        assert len(chunks) > 7
        assert all(0 < len(c.text) <= 500 for c in chunks)
        assert len({c.chunk_id for c in chunks}) == len(chunks)

def test_cosine_and_filter():
    docs = load_documents("data/raw")
    chunks = chunk_documents(docs, size=500)
    vectors = np.zeros((len(chunks), 2))
    vectors[0] = [1, 0]
    assert cosine_scores(np.array([[1, 0], [0, 1]]), np.array([1, 0])).tolist() == [1, 0]
    retriever = NumpyRetriever(chunks, vectors)
    assert retriever.query(np.array([1, 0]), top_k=1)[0].chunk.chunk_id == chunks[0].chunk_id
    assert all(h.chunk.category == "identity" for h in retriever.query(np.array([1, 0]), category="identity"))

def test_citation_must_be_verbatim():
    chunk = chunk_documents(load_documents("data/raw"))[0]
    hit = Hit(chunk=chunk, score=0.9)
    good = Answer(answer="Supported", grounded=True, citations=[Citation(doc_id=chunk.doc_id, chunk_id=chunk.chunk_id, quote=chunk.text[:25])])
    assert validate_answer(good, [hit]).grounded
    bad = good.model_copy(deep=True)
    bad.citations[0].quote = "invented statement"
    assert not validate_answer(bad, [hit]).grounded
