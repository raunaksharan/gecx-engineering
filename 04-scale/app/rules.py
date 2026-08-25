from .models import Customer, Product


def eligible_products(customer: Customer, products: list[Product]) -> list[Product]:
    """Apply hard product constraints before the LLM sees any options.

    I would keep this boundary in a real system too. An LLM can be very good
    at deciding which eligible product is most relevant, but it should not be
    the authority for contractual eligibility rules. That distinction also
    makes this component deterministic and straightforward to unit test.
    """

    eligible: list[Product] = []

    for product in products:
        if customer.annual_income < product.min_income:
            continue

        if customer.average_balance < product.min_balance:
            continue

        if customer.monthly_card_spend < product.min_monthly_card_spend:
            continue

        if customer.international_spend < product.min_international_spend:
            continue

        if product.requires_existing_card and "debit_card" not in customer.products:
            continue

        # A customer should not be offered a product they already hold. This
        # looks obvious, but keeping it here prevents the prompt from having
        # to infer state that can be checked exactly in code.
        if product.id in customer.products:
            continue

        eligible.append(product)

    return eligible
