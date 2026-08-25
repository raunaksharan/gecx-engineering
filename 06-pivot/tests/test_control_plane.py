from gecx_platform.control_plane.policy import AutonomyPolicy, PolicyDenied, PolicyEngine

def test_policy_allows_declared_action():
    p = AutonomyPolicy("decision-agent", frozenset({"recommend"}), 8, 0.20)
    PolicyEngine().authorize(p, "recommend")

def test_policy_denies_undeclared_action():
    p = AutonomyPolicy("decision-agent", frozenset({"recommend"}), 8, 0.20)
    try:
        PolicyEngine().authorize(p, "execute")
    except PolicyDenied:
        pass
    else:
        raise AssertionError("undeclared action was allowed")
