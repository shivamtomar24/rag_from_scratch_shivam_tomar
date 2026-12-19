import argparse
from dotenv import load_dotenv
from src.ingest import load_documents, chunk_documents
from src.embeddings import embed_texts
from src.retriever_qdrant import connect, index

def main():
    load_dotenv()
    parser = argparse.ArgumentParser()
    parser.add_argument('--strategy', choices=['fixed','section'], default='section')
    args = parser.parse_args()
    chunks = chunk_documents(load_documents('data/raw'), strategy=args.strategy)
    index(connect(), chunks, embed_texts([c.text for c in chunks]))
    print(f'Indexed {len(chunks)} chunks. Re-running updates deterministic IDs.')

if __name__ == '__main__':
    main()
