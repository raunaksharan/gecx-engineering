from datetime import datetime, timezone

import pytest
from pydantic import ValidationError

from app.contracts import CustomerFeatureContract


def test_feature_contract_accepts_valid_record():
    record = CustomerFeatureContract(
        customer_id="C123",
        average_balance=10000,
        monthly_card_spend=1500,
        international_spend=300,
        feature_timestamp=datetime.now(timezone.utc),
        feature_version="features-v7",
    )

    assert record.customer_id == "C123"


def test_feature_contract_rejects_negative_balance():
    with pytest.raises(ValidationError):
        CustomerFeatureContract(
            customer_id="C123",
            average_balance=-1,
            monthly_card_spend=1500,
            international_spend=300,
            feature_timestamp=datetime.now(timezone.utc),
            feature_version="features-v7",
        )
