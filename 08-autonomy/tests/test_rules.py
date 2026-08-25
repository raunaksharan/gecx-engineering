from app.models import Customer, Product
from app.rules import eligible_products


def customer(**overrides) -> Customer:
    data = {
        "customer_id": "TEST",
        "age": 34,
        "annual_income": 120000,
        "average_balance": 45000,
        "products": ["checking", "savings", "debit_card"],
        "monthly_card_spend": 5200,
        "international_spend": 1800,
    }
    data.update(overrides)
    return Customer(**data)


def products() -> list[Product]:
    return [
        Product(
            id="travel_card",
            name="Travel Card",
            description="Travel product",
            category="credit_card",
            min_income=90000,
            min_monthly_card_spend=3500,
            min_international_spend=500,
            requires_existing_card=True,
        ),
        Product(
            id="wealth_plus",
            name="Wealth Plus",
            description="Premium banking",
            category="deposit",
            min_income=100000,
            min_balance=35000,
        ),
    ]


def test_high_value_customer_is_eligible_for_both_products():
    result = eligible_products(customer(), products())
    assert {product.id for product in result} == {"travel_card", "wealth_plus"}


def test_low_income_customer_is_not_eligible_for_premium_products():
    result = eligible_products(
        customer(annual_income=60000, average_balance=5000),
        products(),
    )
    assert result == []


def test_existing_product_is_not_offered_again():
    result = eligible_products(
        customer(products=["checking", "savings", "debit_card", "travel_card"]),
        products(),
    )
    assert [product.id for product in result] == ["wealth_plus"]


def test_travel_card_requires_debit_card():
    result = eligible_products(
        customer(products=["checking", "savings"]),
        products(),
    )
    assert [product.id for product in result] == ["wealth_plus"]
