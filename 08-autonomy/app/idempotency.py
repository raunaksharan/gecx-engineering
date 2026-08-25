import hashlib


def recommendation_key(
    customer_id: str,
    feature_version: str,
    model_version: str,
    recommendation_date: str,
) -> str:
    """Create a stable business id for safe retries and replay.

    ADF and API clients can retry after timeouts. The same logical request must
    therefore resolve to the same identity instead of creating duplicate CRM
    actions.
    """

    raw = "|".join(
        [customer_id, feature_version, model_version, recommendation_date]
    )
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:24]
