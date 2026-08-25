from __future__ import annotations

import asyncio
import json
from typing import Protocol

from google import genai
from google.genai import types

from .models import Customer, Product, Recommendation
from .observability import Metrics
from .prompts import build_recommendation_prompt
from .settings import settings


class LLMClient(Protocol):
    async def generate(
        self,
        prompt: str,
        schema: type[Recommendation],
    ) -> tuple[Recommendation, int, int]: ...


class GeminiClient:
    """Thin provider adapter.

    The rest of the application never needs to know the Gemini SDK's response
    shape. That matters when provider APIs change or when a test needs a fake
    model that returns a deterministic response.
    """

    def __init__(self) -> None:
        self.client = genai.Client(api_key=settings.gemini_api_key)

    async def generate(
        self,
        prompt: str,
        schema: type[Recommendation],
    ) -> tuple[Recommendation, int, int]:
        def call():
            return self.client.models.generate_content(
                model=settings.gemini_model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=schema,
                    temperature=0.2,
                ),
            )

        # The SDK call is synchronous, so move it off the event loop. This
        # prevents one model request from blocking unrelated FastAPI requests.
        response = await asyncio.to_thread(call)

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        usage = getattr(response, "usage_metadata", None)
        prompt_tokens = getattr(usage, "prompt_token_count", 0) or 0
        output_tokens = getattr(usage, "candidates_token_count", 0) or 0

        return (
            Recommendation.model_validate_json(response.text),
            prompt_tokens,
            output_tokens,
        )


class RecommendationAgent:
    def __init__(self, llm: LLMClient, metrics: Metrics) -> None:
        self.llm = llm
        self.metrics = metrics

    async def recommend(
        self,
        customer: Customer,
        products: list[Product],
    ) -> Recommendation:
        if not products:
            raise ValueError("No eligible products were found.")

        context = [
            {
                "id": product.id,
                "name": product.name,
                "description": product.description,
            }
            for product in products
        ]

        prompt = build_recommendation_prompt(
            customer=customer.model_dump(),
            context=context,
        )

        recommendation, prompt_tokens, output_tokens = await self.llm.generate(
            prompt,
            Recommendation,
        )

        self.metrics.prompt_tokens += prompt_tokens
        self.metrics.output_tokens += output_tokens

        allowed_ids = {product.id for product in products}
        if recommendation.next_best_offer not in allowed_ids:
            raise ValueError(
                "Model selected a product outside the retrieved evidence."
            )

        return recommendation
