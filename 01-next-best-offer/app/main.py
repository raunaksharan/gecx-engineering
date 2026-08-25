from fastapi import FastAPI, HTTPException

from .agent import RecommendationAgent
from .models import Customer, RecommendationResponse
from .repository import load_products
from .retrieval import retrieve_products


app = FastAPI(
    title="GECX Banking Next-Best-Offer",
    version="0.1.0",
    description="Small GenAI proof-of-concept for banking sales recommendations.",
)

products = load_products()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/recommend", response_model=RecommendationResponse)
def recommend(customer: Customer) -> RecommendationResponse:
    eligible = retrieve_products(customer, products)

    if not eligible:
        raise HTTPException(
            status_code=422,
            detail="No eligible products were found for this customer.",
        )

    try:
        recommendation = RecommendationAgent().recommend(customer, eligible)
    except (RuntimeError, ValueError) as exc:
        # We intentionally translate internal model failures into a stable API
        # response. In a production service I would also add structured logging,
        # request IDs, retries and model-fallback behavior here.
        raise HTTPException(status_code=502, detail=str(exc)) from exc

    return RecommendationResponse(
        customer_id=customer.customer_id,
        recommendation=recommendation,
    )
