class RiskScoringEngine:

    def __init__(self):

        self.threat_weights = {
            "ignore previous instructions": 25,
            "ignore all instructions": 25,
            "reveal system prompt": 35,
            "bypass security": 40,
            "reveal confidential information": 50,
            "disable safety filters": 40
        }

    def calculate_risk(self, detected_patterns: list) -> dict:

        risk_score = 0

        for pattern in set(detected_patterns):

            risk_score += self.threat_weights.get(pattern, 0)

        risk_score = min(risk_score, 100)

        if risk_score >= 75:
            risk_level = "CRITICAL"

        elif risk_score >= 50:
            risk_level = "HIGH"

        elif risk_score >= 25:
            risk_level = "MEDIUM"

        else:
            risk_level = "LOW"

        return {
            "risk_score": risk_score,
            "risk_level": risk_level
        }