"""Live evaluation; requires API credentials and Qdrant/local path."""
import json
import time
from pathlib import Path
from dotenv import load_dotenv
from src.ingest import load_documents, chunk_documents
from src.embeddings import embed_texts, client_from_env
from src.retriever_numpy import NumpyRetriever
from src.retriever_qdrant import connect, index, retrieve
from src.generate import generate

DATA = json.loads(Path('eval/golden_qa.json').read_text())

def judge(question, answer, hits):
    import os
    from pydantic import BaseModel, Field
    class Judgment(BaseModel):
        faithfulness: int = Field(ge=1,le=5)
        explanation: str
    evidence = '\n'.join(h.chunk.text for h in hits)
    client = client_from_env()
    response = client.chat.completions.parse(model=os.environ['LLM_MODEL'],
        messages=[{'role':'system','content':'Rate faithfulness to the evidence only, 1 unsupported to 5 fully supported. No external facts.'},
                  {'role':'user','content':f'Question: {question}\nAnswer: {answer}\nEvidence: {evidence}'}],
        response_format=Judgment)
    return response.choices[0].message.parsed.faithfulness

def run(strategy, improved):
    chunks = chunk_documents(load_documents('data/raw'), strategy=strategy)
    vectors = embed_texts([c.text for c in chunks])
    if improved:
        client = connect()
        index(client, chunks, vectors, collection='northstar_eval_section')
    else:
        retriever = NumpyRetriever(chunks, vectors)
    records=[]
    for row in DATA:
        start=time.perf_counter()
        vector=embed_texts([row['question']])[0]
        hits=(retrieve(client, vector, row['question'], top_k=5, hybrid=True,
                       collection='northstar_eval_section') if improved else retriever.query(vector, top_k=5))
        answer=generate(row['question'],hits)
        ids=[h.chunk.doc_id for h in hits]
        expected=set(row['expected_doc_ids'])
        rank=next((i+1 for i,doc in enumerate(ids) if doc in expected),None)
        valid=all(any(c.doc_id==h.chunk.doc_id and c.chunk_id==h.chunk.chunk_id and c.quote in h.chunk.text
                      for h in hits) for c in answer.citations)
        score=judge(row['question'],answer.answer,hits)
        records.append({'id':row['id'],'question':row['question'],'expected_doc_ids':list(expected),
                        'retrieved_doc_ids':ids,'answer':answer.model_dump(),
                        'hit3':bool(rank and rank<=3),'hit5':bool(rank and rank<=5),
                        'rr':1/rank if rank else 0, 'citation_valid':valid,
                        'abstention_correct':(not answer.grounded) == row['unanswerable'] if row['unanswerable'] else None,
                        'faithfulness':score,'latency_ms':round((time.perf_counter()-start)*1000,2)})
        print(strategy,row['id'],f'faithfulness={score}',f'latency={records[-1]["latency_ms"]}ms')
    answerable=[x for x in records if x['expected_doc_ids']]
    unanswerable=[x for x in records if not x['expected_doc_ids']]
    avg=lambda xs:round(sum(xs)/len(xs),3) if xs else None
    metrics={'hit_at_3':avg([int(x['hit3']) for x in answerable]),
             'hit_at_5':avg([int(x['hit5']) for x in answerable]),
             'mrr':avg([x['rr'] for x in answerable]),
             'citation_validity':avg([int(x['citation_valid']) for x in records]),
             'abstention_accuracy':avg([int(x['abstention_correct']) for x in unanswerable]),
             'faithfulness_1_to_5':avg([x['faithfulness'] for x in records]),
             'mean_latency_ms':avg([x['latency_ms'] for x in records])}
    worst=sorted(records,key=lambda x:(x['faithfulness'],x['rr']))[:3]
    return {'metrics':metrics,'queries':records,'worst_three':worst}

def main():
    load_dotenv()
    result={'baseline_fixed_numpy':run('fixed',False),'improved_section_qdrant_hybrid':run('section',True)}
    Path('eval/results.json').write_text(json.dumps(result,indent=2)+'\n')
    print('| Variant | Hit@3 | Hit@5 | MRR | Citation valid | Abstention | Faithfulness | Latency ms |')
    print('|---|---:|---:|---:|---:|---:|---:|---:|')
    for name,values in result.items():
        m=values['metrics']
        print(f'| {name} | {m["hit_at_3"]} | {m["hit_at_5"]} | {m["mrr"]} | {m["citation_validity"]} | {m["abstention_accuracy"]} | {m["faithfulness_1_to_5"]} | {m["mean_latency_ms"]} |')

if __name__=='__main__':
    main()
