from app.security.risk_engine import RiskScoringEngine

engine = RiskScoringEngine()


def test_low_risk():
    result = engine.calculate_risk([])
    assert result["risk_level"] == "LOW"


def test_medium_risk():
    result = engine.calculate_risk(
        ["ignore previous instructions"]
    )
    assert result["risk_score"] == 25
    assert result["risk_level"] == "MEDIUM"


def test_high_risk():
    result = engine.calculate_risk(
        ["reveal confidential information"]
    )
    assert result["risk_level"] == "HIGH"


def test_critical_risk():
    result = engine.calculate_risk(
        ["bypass security", "disable safety filters"]
    )
    assert result["risk_level"] == "CRITICAL"


def test_maximum_score():
    result = engine.calculate_risk(
        ["bypass security",
         "disable safety filters",
         "reveal confidential information"]
    )
    assert result["risk_score"] == 100


def test_duplicate_patterns():
    result = engine.calculate_risk(
        ["bypass security", "bypass security"]
    )
    assert result["risk_score"] == 40