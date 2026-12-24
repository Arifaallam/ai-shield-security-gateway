from fastapi import FastAPI
from pydantic import BaseModel, Field
from app.security.prompt_detector import PromptInjectionDetector

app = FastAPI(
    title="AI Shield Security Gateway",
    description="Security gateway for AI applications",
    version="1.0.0"
)

detector = PromptInjectionDetector()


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

    result = detector.detect(request.prompt)

    return result