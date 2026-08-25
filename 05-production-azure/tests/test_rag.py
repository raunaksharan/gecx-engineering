import pytest

from app.models import Customer, Product
from app.rag.embedding import HashEmbedder
from app.rag.retriever import ProductRetriever


@pytest.mark.asyncio
async def test_embedding_is_deterministic():
    embedder = HashEmbedder()
    first = await embedder.embed(["travel card international lounge"])
    second = await embedder.embed(["travel card international lounge"])
    assert first == second


def test_retriever_returns_products_not_already_owned():
    products = [
        Product(
            id="travel_card",
            name="Travel Card",
            description="International travel card with airport lounge benefits.",
            category="credit_card",
        ),
        Product(
            id="cashback_card",
            name="Cashback Card",
            description="Everyday cashback credit card.",
            category="credit_card",
        ),
    ]

    customer = Customer(
        customer_id="C1",
        age=34,
        annual_income=100000,
        average_balance=30000,
        products=["travel_card"],
        monthly_card_spend=4000,
        international_spend=1000,
    )

    result = ProductRetriever(products, HashEmbedder()).retrieve(customer)
    assert all(product.id != "travel_card" for product in result)
