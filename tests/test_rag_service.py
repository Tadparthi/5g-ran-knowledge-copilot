from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.rag_service import RAGService


def test_service_sources_and_ask():
    service = RAGService(ROOT)
    sources = service.list_sources()
    assert len(sources) >= 20

    response = service.ask(
        "High DL PRB utilization high active UE acceptable SINR low throughput",
        top_k=5,
        backend="local",
    )

    assert response["answer"]
    assert response["citations"]
    assert response["retrieved_context"]
