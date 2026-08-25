from __future__ import annotations

from .models import Recommendation


class FakeLLM:
    """Deterministic model double for tests and local debugging."""

    def __init__(self, product_id: str) -> None:
        self.product_id = product_id

    async def generate(self, prompt, schema):
        recommendation = Recommendation(
            next_best_offer=self.product_id,
            confidence=0.91,
            reasons=["Strong customer-product fit in supplied signals."],
            sales_message="You may benefit from this product based on your current banking activity.",
        )
        return recommendation, 42, 28
