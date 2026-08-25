from app.scale import CapacityPlan, funnel_size


def test_capacity_plan_10m_daily_decisions():
    plan = CapacityPlan(daily_decisions=10_000_000)

    assert round(plan.average_rps, 2) == 115.74
    assert round(plan.peak_rps, 2) == 2314.81


def test_expensive_llm_work_is_last_in_funnel():
    result = funnel_size(
        population=10_000_000,
        eligibility_rate=0.30,
        propensity_rate=0.10,
        candidate_rate=0.10,
        llm_rate=1 / 3,
    )

    assert result["eligible"] == 3_000_000
    assert result["propensity"] == 300_000
    assert result["candidates"] == 30_000
    assert result["llm"] == 10_000
