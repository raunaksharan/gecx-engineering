import pytest

from app.agent import RecommendationAgent
from app.fakes import FakeLLM
from app.models import Customer, Product
from app.observability import Metrics
from app.orchestrator import RecommendationOrchestrator
from app.tools import InMemoryCustomerTool, ProductSearchTool


class FakeRetriever:
    def __init__(self, products):
        self.products = products

    def retrieve(self, customer):
        return self.products


@pytest.mark.asyncio
async def test_orchestrator_moves_through_recommendation_flow():
    customer = Customer(
        customer_id="C1",
        age=34,
        annual_income=100000,
        average_balance=30000,
        products=[],
        monthly_card_spend=4000,
        international_spend=1000,
    )
    product = Product(
        id="travel_card",
        name="Travel Card",
        description="Travel product.",
        category="credit_card",
    )

    customers = InMemoryCustomerTool({"C1": customer})
    products = ProductSearchTool(FakeRetriever([product]))
    agent = RecommendationAgent(FakeLLM("travel_card"), Metrics())
    orchestrator = RecommendationOrchestrator(customers, products, agent)

    metrics = Metrics()
    state = await orchestrator.run("C1", metrics, "test-request")

    assert state.recommendation is not None
    assert state.recommendation.next_best_offer == "travel_card"
    assert "retrieve" in metrics.latency_ms
    assert "reason" in metrics.latency_ms
