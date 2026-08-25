from datetime import datetime

from pydantic import BaseModel, Field


class CustomerFeatureContract(BaseModel):
    """Versioned contract between the data platform and GECX.

    The important boundary is intentional: GECX receives curated business
    signals, not arbitrary raw transaction records. Rejecting malformed data
    here is cheaper and safer than debugging an incorrect recommendation later.
    """

    customer_id: str
    average_balance: float = Field(ge=0)
    monthly_card_spend: float = Field(ge=0)
    international_spend: float = Field(ge=0)
    feature_timestamp: datetime
    feature_version: str
