from fastapi.testclient import TestClient
from src.api import app
from src.models import Answer

def test_health():
    assert TestClient(app).get('/health').json()['status']=='ok'

def test_request_validation():
    client=TestClient(app)
    assert client.post('/ask',json={'question':'x'}).status_code==422
    assert client.post('/ask',json={'question':'valid question','top_k':0}).status_code==422
    assert client.post('/ingest',json={'strategy':'invalid'}).status_code==422

def test_ask_mocked(monkeypatch):
    import src.api as api
    monkeypatch.setattr(api,'connect',lambda:object())
    monkeypatch.setattr(api,'embed_texts',lambda x:[[1.0,0.0]])
    monkeypatch.setattr(api,'retrieve',lambda *a,**k:[])
    monkeypatch.setattr(api,'generate',lambda *a,**k:Answer(answer='Not available',citations=[],grounded=False))
    response=TestClient(app).post('/ask',json={'question':'Test unknown question'})
    assert response.status_code==200
    assert response.json()['grounded'] is False
    assert 'latency_ms' in response.json()
