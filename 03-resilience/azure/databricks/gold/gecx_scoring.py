import httpx

endpoint = dbutils.widgets.get("gecx_endpoint")
candidates = spark.table("gold.offer_candidates").limit(1000).collect()

# This is intentionally a small integration example. A production batch path
# would use bounded concurrency, retry/backoff, idempotency keys, and a proper
# batch endpoint rather than issuing one unbounded request per row.
with httpx.Client(timeout=15.0) as client:
    for row in candidates:
        response = client.post(
            endpoint,
            json={
                "customer_id": row["customer_id"],
                "candidate_product": row["candidate_product"],
            },
        )
        response.raise_for_status()
