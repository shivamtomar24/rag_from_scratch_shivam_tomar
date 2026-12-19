"""Phase 1: index in RAM, inspect top-k, then generate cited answers."""
import argparse
from pathlib import Path
from src.ingest import load_documents, chunk_documents
from src.embeddings import embed_texts
from src.retriever_numpy import NumpyRetriever
from src.generate import generate

QUESTIONS = [
    "How soon must a lost company laptop be reported?",
    "Can a contractor retain VPN access after their engagement ends?",
    "What is the CEO's favorite color?",
]

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/raw")
    parser.add_argument("--strategy", choices=["fixed", "section"], default="section")
    parser.add_argument("--size", type=int, default=900)
    parser.add_argument("--overlap", type=int, default=120)
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--category", default=None)
    parser.add_argument("--question", action="append", help="Repeat for custom questions")
    args = parser.parse_args()
    docs = load_documents(Path(args.data))
    chunks = chunk_documents(docs, args.strategy, args.size, args.overlap)
    print(f"Loaded {len(docs)} documents and {len(chunks)} chunks ({args.strategy}).")
    retriever = NumpyRetriever(chunks, embed_texts([c.text for c in chunks]))
    for question in args.question or QUESTIONS:
        print(f"\nQUESTION: {question}")
        query_vector = embed_texts([question])[0]
        hits = retriever.query(query_vector, args.top_k, args.category)
        for hit in hits:
            print(f"  {hit.score:+.4f}  {hit.chunk.chunk_id} [{hit.chunk.category}] "
                  f"{hit.chunk.text[:180].replace(chr(10), ' ')}...")
        answer = generate(question, hits)
        print("ANSWER:", answer.model_dump_json(indent=2))

if __name__ == "__main__":
    main()
