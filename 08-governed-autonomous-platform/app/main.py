from __future__ import annotations

from fastapi import FastAPI, HTTPException

from .agent import GeminiClient, RecommendationAgent
from .models import Customer, RecommendationResponse
from .observability import Metrics, new_request_id
from .orchestrator import RecommendationOrchestrator
from .rag.embedding import HashEmbedder
from .rag.retriever import ProductRetriever
from .repository import load_products
from .tools import InMemoryCustomerTool, ProductSearchTool


app = FastAPI(
    title="GECX Banking Next-Best-Offer",
    version="0.2.0",
    description="Agentic RAG proof-of-concept for banking sales.",
)

products = load_products()
retriever = ProductRetriever(products, HashEmbedder())
product_tool = ProductSearchTool(retriever)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/recommend", response_model=RecommendationResponse)
async def recommend(customer: Customer) -> RecommendationResponse:
    """Run the complete recommendation state machine.

    The endpoint owns request concerns only. Customer lookup, retrieval,
    generation and validation remain in their own components. This makes the
    route boring, which is usually a good sign in service code.
    """

    request_id = new_request_id()
    metrics = Metrics()

    customer_tool = InMemoryCustomerTool({customer.customer_id: customer})
    agent = RecommendationAgent(GeminiClient(), metrics)
    orchestrator = RecommendationOrchestrator(
        customer_tool=customer_tool,
        product_tool=product_tool,
        agent=agent,
    )

    try:
        state = await orchestrator.run(
            customer.customer_id,
            metrics,
            request_id,
        )
    except (RuntimeError, ValueError) as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Recommendation failed: {exc}",
        ) from exc

    if state.errors:
        raise HTTPException(status_code=422, detail=state.errors)

    return RecommendationResponse(
        customer_id=customer.customer_id,
        recommendation=state.recommendation,
    )
