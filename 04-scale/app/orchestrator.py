from __future__ import annotations

from .agent import RecommendationAgent
from .observability import Metrics, traced
from .state import AgentStage, AgentState
from .tools import CustomerTool, ProductTool


class RecommendationOrchestrator:
    """Explicit state-machine orchestration for the recommendation flow."""

    def __init__(
        self,
        customer_tool: CustomerTool,
        product_tool: ProductTool,
        agent: RecommendationAgent,
    ) -> None:
        self.customer_tool = customer_tool
        self.product_tool = product_tool
        self.agent = agent

    async def run(
        self,
        customer_id: str,
        metrics: Metrics,
        request_id: str,
    ) -> AgentState:
        # PLAN: retrieve the customer through a tool boundary. In a real system
        # this is where authorization and request-level policy checks belong.
        customer = await self.customer_tool.get_customer(customer_id)
        state = AgentState(customer=customer)

        state.stage = AgentStage.RETRIEVE
        with traced("retrieve", metrics, request_id):
            state.retrieved_products = await self.product_tool.search_products(
                customer
            )

        if not state.retrieved_products:
            state.errors.append("No eligible products were found.")
            return state

        state.stage = AgentStage.REASON
        with traced("reason", metrics, request_id):
            state.recommendation = await self.agent.recommend(
                customer,
                state.retrieved_products,
            )

        state.stage = AgentStage.VALIDATE
        with traced("validate", metrics, request_id):
            allowed = {p.id for p in state.retrieved_products}
            if state.recommendation.next_best_offer not in allowed:
                state.errors.append("Recommendation escaped retrieved context.")

        state.stage = AgentStage.RESPOND
        return state
