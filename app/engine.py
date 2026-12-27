import json
import math
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE / "model" / "model.json"
MODEL = json.loads(MODEL_PATH.read_text())

def predict(tenure_months: int, monthly_charges_usd: float) -> dict:
    values = [tenure_months, monthly_charges_usd]

    for value in values:
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            raise ValueError("Inputs must be finite numbers")

    if not 0 <= tenure_months <= 120:
        raise ValueError("tenure_months must be between 0 and 120")
    if not 0 <= monthly_charges_usd <= 500:
        raise ValueError("monthly_charges_usd must be between 0 and 500")

    z = MODEL["bias"]
    for w, v, mean, scale in zip(
        MODEL["weights"], values, MODEL["mean"], MODEL["scale"]
    ):
        z += w * ((v - mean) / scale)

    probability = 1 / (1 + math.exp(-z))
    prediction = int(probability >= MODEL["threshold"])

    return {
        "churn_probability": round(probability, 6),
        "prediction": prediction,
        "prediction_label": "Likely to Churn" if prediction else "Likely to Stay",
        "model_version": MODEL["version"],
    }
