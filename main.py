from fastapi import FastAPI
from pydantic import BaseModel, Field

from risk_engine.engine import assess_risk


app = FastAPI(
    title="AI Risk Manager API",
    description="Explainable AI risk assessment and mitigation API",
    version="1.0.0",
)


class AssessmentRequest(BaseModel):
    system_name: str = Field(default="Unnamed AI System", max_length=120)
    description: str = Field(min_length=20, max_length=10000)
    deployment: str = Field(default="General")
    data_sensitivity: str = Field(default="Unknown")
    human_oversight: bool = True


@app.get("/health")
def health():
    return {"status": "healthy", "service": "ai-risk-manager"}


@app.post("/assess")
def assess(request: AssessmentRequest):
    return assess_risk(
        description=request.description,
        system_name=request.system_name,
        deployment=request.deployment,
        data_sensitivity=request.data_sensitivity,
        human_oversight=request.human_oversight,
    )
