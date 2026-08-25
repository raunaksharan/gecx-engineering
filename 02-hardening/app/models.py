from pydantic import BaseModel, Field


class Customer(BaseModel):
    """Synthetic customer data used by the demo.

    Keeping this model separate from the API request model makes it easier to
    replace the JSON fixture with a real CRM adapter later without leaking
    storage concerns into the recommendation code.
    """

    customer_id: str
    age: int = Field(ge=18)
    annual_income: float = Field(ge=0)
    average_balance: float = Field(ge=0)
    products: list[str] = Field(default_factory=list)
    monthly_card_spend: float = Field(ge=0)
    international_spend: float = Field(ge=0)


class Product(BaseModel):
    id: str
    name: str
    description: str
    category: str
    min_income: float = 0
    min_balance: float = 0
    min_monthly_card_spend: float = 0
    min_international_spend: float = 0
    requires_existing_card: bool = False


class Recommendation(BaseModel):
    next_best_offer: str
    confidence: float = Field(ge=0, le=1)
    reasons: list[str] = Field(min_length=1, max_length=4)
    sales_message: str = Field(min_length=1)


class RecommendationResponse(BaseModel):
    customer_id: str
    recommendation: Recommendation
