from .models import Customer, Product


def retrieve_products(customer: Customer, products: list[Product]) -> list[Product]:
    """Return products that pass deterministic eligibility checks.

    This is deliberately called 'retrieval' even though the corpus is tiny.
    In a larger implementation this function could be backed by vector search,
    hybrid search, or a product-knowledge service without changing the agent API.
    """

    from .rules import eligible_products

    return eligible_products(customer, products)
