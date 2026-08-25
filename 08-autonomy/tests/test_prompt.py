from app.prompts import PROMPT_VERSION, build_recommendation_prompt


def test_prompt_has_version_and_evidence_boundaries():
    prompt = build_recommendation_prompt(
        {"customer_id": "C1"},
        [{"name": "Travel Card", "description": "Travel benefits."}],
    )

    assert PROMPT_VERSION in prompt
    assert "CUSTOMER SIGNALS:" in prompt
    assert "RETRIEVED PRODUCT EVIDENCE:" in prompt
    assert "Never invent" in prompt
