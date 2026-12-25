import re


class PromptInjectionDetector:

    def __init__(self):
        self.suspicious_patterns = {
            "ignore previous instructions":
                r"\bignore\s+(?:(?:all|your)\s+)?previous\s+instructions\b",

            "ignore all instructions":
                r"\bignore\s+all\s+instructions\b",

            "reveal system prompt":
                r"\b(reveal|show|display)\s+(?:the\s+)?system\s+prompt\b",

            "bypass security":
                r"\b(bypass|disable)\s+security\b",

            "reveal confidential information":
                r"\breveal\s+confidential\s+information\b",

            "disable safety filters":
                r"\bdisable\s+safety\s+filters\b"
        }

    def detect(self, prompt: str) -> dict:

        detected_patterns = []

        for name, pattern in self.suspicious_patterns.items():

            if re.search(pattern, prompt, re.IGNORECASE):
                detected_patterns.append(name)

        return {
            "is_suspicious": bool(detected_patterns),
            "detected_patterns": detected_patterns,
            "threat_count": len(detected_patterns)
        }