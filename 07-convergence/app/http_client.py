from __future__ import annotations

import httpx


class CRMHttpClient:
    """Minimal async HTTP adapter for a future CRM integration.

    We keep HTTP concerns here rather than scattering `httpx` calls through
    agent code. That gives us one place to configure timeouts, retries and
    authentication when this proof-of-concept eventually talks to a service.
    """

    def __init__(self, base_url: str, timeout: float = 5.0) -> None:
        self.client = httpx.AsyncClient(
            base_url=base_url,
            timeout=httpx.Timeout(timeout),
        )

    async def get_customer(self, customer_id: str) -> dict:
        response = await self.client.get(f"/customers/{customer_id}")
        response.raise_for_status()
        return response.json()

    async def close(self) -> None:
        await self.client.aclose()
