from fastapi import FastAPI
from pydantic import BaseModel, Field

from app.security.prompt_detector import PromptInjectionDetector
from app.security.risk_engine import RiskScoringEngine


app = FastAPI(
    title="AI Shield Security Gateway",
    description="Security gateway for AI applications",
    version="1.1.0"
)

detector = PromptInjectionDetector()
risk_engine = RiskScoringEngine()


class PromptRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=10000)


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Shield",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/api/v1/scan")
def scan_prompt(request: PromptRequest):

    detection_result = detector.detect(request.prompt)

    risk_result = risk_engine.calculate_risk(
        detection_result["detected_patterns"]
    )

    return {
        **detection_result,
        **risk_result
    }