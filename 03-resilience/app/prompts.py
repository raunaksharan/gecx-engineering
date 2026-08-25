PROMPT_VERSION = "nboc-v2"


def build_recommendation_prompt(customer: dict, context: list[dict]) -> str:
    """Build a bounded, explicit prompt.

    The prompt deliberately separates instructions, customer signals, and
    retrieved evidence. This makes prompt-level regression tests possible and
    reduces the chance that product text accidentally becomes an instruction.
    """

    evidence = "\n".join(
        f"- {item['name']}: {item['description']}"
        for item in context
    )

    return f"""
SYSTEM TASK: Banking relationship-manager recommendation.

PROMPT VERSION: {PROMPT_VERSION}

INSTRUCTIONS:
1. Select exactly one product from the supplied evidence.
2. Never invent a product, benefit, rate, eligibility rule, or customer fact.
3. Explain the choice using only supplied customer signals.
4. Return 1-4 concise reasons.
5. Write a short, non-promissory sales message.
6. Confidence must represent confidence in relevance, not approval or creditworthiness.

CUSTOMER SIGNALS:
{customer}

RETRIEVED PRODUCT EVIDENCE:
{evidence}
""".strip()
