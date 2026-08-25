from google import genai
from google.genai import types

from .models import Customer, Product, Recommendation
from .settings import settings


class RecommendationAgent:
    def __init__(self) -> None:
        self.client = genai.Client(api_key=settings.gemini_api_key)

    def recommend(
        self,
        customer: Customer,
        products: list[Product],
    ) -> Recommendation:
        if not products:
            raise ValueError("No eligible products were found for this customer.")

        # We pass only the information needed for this decision. This is a
        # useful privacy habit even in a synthetic demo: the model does not
        # need an entire customer record if a smaller decision context works.
        product_context = [
            {
                "id": product.id,
                "name": product.name,
                "description": product.description,
            }
            for product in products
        ]

        prompt = f"""
You are a banking relationship-manager assistant.

Select exactly one product from the eligible products below.

Rules:
- Only recommend a product present in the eligible list.
- Base the recommendation on observable customer signals.
- Do not invent benefits, prices, rates, eligibility, or customer facts.
- Keep reasons concrete and tied to the supplied data.
- Write a professional sales message without making financial promises.
- Return the confidence as a number from 0 to 1.

Customer:
{customer.model_dump_json(indent=2)}

Eligible products:
{product_context}
"""

        # Structured output is important here. Parsing free-form model prose is
        # fragile and creates a surprising amount of failure handling in small
        # services. Pydantic gives us a hard contract at the boundary instead.
        response = self.client.models.generate_content(
            model=settings.gemini_model,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=Recommendation,
                temperature=0.2,
            ),
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        return Recommendation.model_validate_json(response.text)
