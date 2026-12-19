# RAG From Scratch: Enterprise Policy Assistant

**Author:** Shivam Tomar | **License:** MIT | **Python:** 3.11+

Enterprise policies overlap, and naive semantic search can miss exact deadlines or cite unrelated paragraphs. This portfolio project builds a transparent RAG pipeline over seven fully synthetic enterprise IT policies, compares dense and hybrid retrieval, and exposes validated answers through FastAPI.

## Architecture

```text
7 synthetic Markdown policies
          |
    metadata loader
          |
 fixed / section-aware chunking
          |
   embedding API
          |
   +------+------------------+
   |                         |
NumPy dense                 Qdrant
baseline                    dense + hashed-token sparse
   |                         | (Prefetch + RRF)
   +-----------+-------------+
               |
         top-k context
               |
      LLM structured answer
               |
    quote + citation validation
               |
     FastAPI /ask + evaluation
```

## Stack
Python 3.11+, NumPy, Pydantic v2, OpenAI-compatible API, Qdrant, FastAPI, Uvicorn, pytest, pypdf, python-dotenv, Docker (optional).

## VS Code / Windows PowerShell quick start (no Docker required)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and replace `OPENAI_API_KEY`, `LLM_MODEL`, `EMBEDDING_MODEL` placeholders. Your chosen provider must support embeddings and structured chat completion parsing. API calls incur provider charges.

```powershell
python -m pytest -q
python -m src.cli --strategy section
python -m src.index_qdrant
python -m uvicorn src.api:app --reload
```

Visit [API docs](http://127.0.0.1:8000/docs) to use `POST /ingest`, `POST /ask`, and `GET /health`. `/ingest` must run once before `/ask`; `src.index_qdrant` also indexes. Default Qdrant storage is `./qdrant_local` and does not need Docker. Stop Uvicorn before running the evaluation or another Qdrant client against the same local path because local Qdrant locks storage.

### Optional Docker

```powershell
docker compose up --build -d
```

Use the Docker API on port 8000. Docker Compose starts both the API and Qdrant; call `/ingest` once to populate the collection. If Docker isn't installed, use the local-path commands above instead.

## API example

```bash
curl -X POST http://127.0.0.1:8000/ask -H 'Content-Type: application/json' -d '{"question":"How soon must a lost laptop be reported?","top_k":5,"hybrid":true}'
```

Response shape (illustrative, not a measured model response):

```json
{"answer":"A missing laptop must be reported within one hour of discovery.","citations":[{"doc_id":"IT-103","chunk_id":"IT-103::c003","quote":"A missing laptop must be reported to the security incident channel within one hour of discovery"}],"grounded":true,"latency_ms":123.4,"retrieved_chunks":[]}
```

The illustrative `chunk_id` and latency are not actual execution output. Real responses include retrieved chunk objects.

## Evaluation

```powershell
python -m eval.run_eval
```

The 20-question golden set includes 3 unanswerable questions. The script writes `eval/results.json`, prints a Markdown comparison, and saves the three worst query traces per variant. The baseline uses fixed chunks + NumPy dense retrieval; the improved system uses section chunks + Qdrant dense/sparse RRF. Judge calls and embedding/generation calls incur API costs.

| Variant | Hit@3 | Hit@5 | MRR | Citation validity | Abstention accuracy | Faithfulness /5 | Mean latency |
|---|---|---|---|---|---|---|---|
| Fixed + NumPy | Not run | Not run | Not run | Not run | Not run | Not run | Not run |
| Section + Qdrant hybrid | Not run | Not run | Not run | Not run | Not run | Not run | Not run |

Metrics must come from a real run, not fabricated results. Retrieval metrics score a hit when any expected document appears in the top-k; abstention accuracy is measured on the three unanswerable questions. Citation validity checks exact substrings, not semantic entailment.

## Important limitations

- Synthetic documents and thresholds are fictional, not actual company policies.
- The sparse retriever is a simple deterministic hashed bag-of-words baseline, **not BM25 or SPLADE**. Hash collisions are possible.
- The section chunker is heading/paragraph-aware and uses character lengths, not tokenizer token counts.
- Reindexing with a different chunking strategy in the **same collection** may leave stale chunks. Use a fresh collection for strict comparisons.
- The answer validator checks exact quote membership but cannot prove the entire answer is supported. No calibrated abstention threshold or semantic verification is implemented.
- No authentication, rate limiting, observability, or robust retry/backoff; this is a portfolio reference, not a hardened production deployment.
- Scanned PDFs require OCR; only text PDFs are supported.

## What I learned / next steps

Built document parsing, chunking, embeddings, cosine ranking, Qdrant indexing, RRF fusion, structured generation, API endpoints, and evaluation without a high-level RAG orchestration framework. Next: add cross-encoder reranking, calibrated abstention, streaming, tracing, incremental ingestion, and optional Whisper/ASR document input.

## License

MIT License, copyright 2026 Shivam Tomar. See `LICENSE`.
