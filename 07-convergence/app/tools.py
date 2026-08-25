from __future__ import annotations

from typing import Protocol

from .models import Customer, Product


class CustomerTool(Protocol):
    async def get_customer(self, customer_id: str) -> Customer: ...


class ProductTool(Protocol):
    async def search_products(
        self,
        customer: Customer,
    ) -> list[Product]: ...


class InMemoryCustomerTool:
    """Tool adapter used by the demo and tests.

    The protocol is the important part. Replacing this with an HTTP CRM client
    does not require changing the agent's orchestration logic.
    """

    def __init__(self, customers: dict[str, Customer]) -> None:
        self.customers = customers

    async def get_customer(self, customer_id: str) -> Customer:
        return self.customers[customer_id]


class ProductSearchTool:
    def __init__(self, retriever) -> None:
        self.retriever = retriever

    async def search_products(self, customer: Customer) -> list[Product]:
        return self.retriever.retrieve(customer)
