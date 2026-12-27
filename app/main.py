import logging
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, ConfigDict, Field

from .engine import predict, MODEL

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("churn-api")

app = FastAPI(
    title="Customer Churn Prediction API",
    version=MODEL["version"],
    description="Educational MLOps capstone API for customer churn prediction.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")


class PredictionInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    tenure_months: int = Field(strict=True, ge=0, le=120)
    monthly_charges_usd: float = Field(strict=True, ge=0, le=500, allow_inf_nan=False)

@app.get("/health")
def health():
    return {"status": "ok", "model_version": MODEL["version"]}

@app.get("/ready")
def ready():
    return {"status": "ready", "model_version": MODEL["version"]}

@app.post("/predict")
def prediction(body: PredictionInput):
    try:
        result = predict(body.tenure_months, body.monthly_charges_usd)
        logger.info("Prediction completed successfully; model=%s", MODEL["version"])
        return result
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
