"""API; injection-friendly helper functions for offline tests."""
from time import perf_counter
from fastapi import FastAPI
from pydantic import BaseModel, Field
from src.models import Answer, Hit
from src.ingest import load_documents, chunk_documents
from src.embeddings import embed_texts
from src.generate import generate
from src.retriever_qdrant import connect, index, retrieve

app = FastAPI(title='RAG From Scratch - Shivam Tomar', version='1.0.0')

class IngestRequest(BaseModel):
    strategy: str = 'section'

class AskRequest(BaseModel):
    question: str = Field(min_length=3)
    top_k: int = Field(default=5, ge=1, le=20)
    category: str | None = None
    hybrid: bool = True

class AskResponse(BaseModel):
    answer: str
    citations: list
    grounded: bool
    latency_ms: float
    retrieved_chunks: list[Hit]

@app.get('/health')
def health():
    return {'status':'ok', 'service':'rag-from-scratch'}

@app.post('/ingest')
def ingest(request: IngestRequest):
    if request.strategy not in {'fixed','section'}:
        from fastapi import HTTPException
        raise HTTPException(422, 'strategy must be fixed or section')
    chunks = chunk_documents(load_documents('data/raw'), strategy=request.strategy)
    index(connect(), chunks, embed_texts([c.text for c in chunks]))
    return {'indexed_chunks':len(chunks), 'strategy':request.strategy}

@app.post('/ask', response_model=AskResponse)
def ask(request: AskRequest):
    start = perf_counter()
    hits = retrieve(connect(), embed_texts([request.question])[0], request.question,
                    top_k=request.top_k, category=request.category, hybrid=request.hybrid)
    answer = generate(request.question, hits)
    return AskResponse(**answer.model_dump(), latency_ms=round((perf_counter()-start)*1000,2), retrieved_chunks=hits)
