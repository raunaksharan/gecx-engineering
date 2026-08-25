class DataAgent:
    """Data capability.

    This component may validate and transform approved data sources, but it has
    no authority to approve customer decisions or change compliance policy.
    """

    capabilities = frozenset({
        "validate_data",
        "refresh_features",
        "request_missing_data",
    })
