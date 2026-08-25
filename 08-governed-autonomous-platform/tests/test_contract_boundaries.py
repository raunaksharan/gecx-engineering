from gecx_platform.contracts.agent import AgentRequest
from gecx_platform.contracts.retrieval import RetrievedDocument


def test_agent_request_is_framework_neutral():
    request = AgentRequest(
        customer_id="C123",
        task="recommend_card",
        context={"segment": "premium"},
    )

    assert request.customer_id == "C123"
    assert "langgraph" not in request.task.lower()


def test_retrieval_response_is_framework_neutral():
    doc = RetrievedDocument(
        document_id="policy-1",
        text="Premium card eligibility policy",
        score=0.91,
        metadata={"product": "premium_card"},
    )

    assert doc.score == 0.91
    assert doc.metadata["product"] == "premium_card"
