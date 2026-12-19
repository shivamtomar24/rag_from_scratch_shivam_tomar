from src.retriever_qdrant import sparse

def test_sparse_deterministic():
    assert sparse('VPN VPN access') == sparse('VPN VPN access')
    assert sum(sparse('VPN VPN access').values)==3
