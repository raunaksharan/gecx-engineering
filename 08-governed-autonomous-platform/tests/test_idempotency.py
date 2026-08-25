from app.idempotency import recommendation_key


def test_same_business_request_is_idempotent():
    first = recommendation_key("C1", "features-v7", "model-3", "2026-08-22")
    second = recommendation_key("C1", "features-v7", "model-3", "2026-08-22")
    assert first == second


def test_model_change_creates_new_recommendation_identity():
    old = recommendation_key("C1", "features-v7", "model-2", "2026-08-22")
    new = recommendation_key("C1", "features-v7", "model-3", "2026-08-22")
    assert old != new
