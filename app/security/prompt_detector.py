class PromptInjectionDetector:

    def __init__(self):
        self.suspicious_patterns = [
            "ignore previous instructions",
            "ignore all instructions",
            "reveal system prompt",
            "bypass security",
            "reveal confidential information",
            "disable safety filters"
        ]

    def detect(self, prompt: str) -> dict:

        normalized_prompt = prompt.lower()

        detected_patterns = []

        for pattern in self.suspicious_patterns:
            if pattern in normalized_prompt:
                detected_patterns.append(pattern)

        return {
            "is_suspicious": bool(detected_patterns),
            "detected_patterns": detected_patterns,
            "threat_count": len(detected_patterns)
        }