import json
import math
from collections.abc import Mapping
from pathlib import Path
from typing import Any

BASE = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE / "model" / "model.json"
MODEL = json.loads(MODEL_PATH.read_text(encoding="utf-8"))


def predict(features: Mapping[str, int | float]) -> dict[str, Any]:
    expected_features = MODEL["features"]
    if set(features) != set(expected_features):
        raise ValueError("Input fields do not match the model features")

    values = []
    for name in expected_features:
        value = features[name]
        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not math.isfinite(value)
        ):
            raise ValueError(f"{name} must be a finite number")

        minimum, maximum = MODEL["feature_ranges"][name]
        if not minimum <= value <= maximum:
            raise ValueError(f"{name} must be between {minimum} and {maximum}")
        values.append(value)

    z = MODEL["bias"]
    for weight, value, mean, scale in zip(
        MODEL["weights"], values, MODEL["mean"], MODEL["scale"]
    ):
        z += weight * ((value - mean) / scale)

    if z >= 0:
        probability = 1 / (1 + math.exp(-z))
    else:
        exp_z = math.exp(z)
        probability = exp_z / (1 + exp_z)
    prediction = int(probability >= MODEL["threshold"])

    return {
        "churn_probability": round(probability, 6),
        "prediction": prediction,
        "prediction_label": "Likely to Churn" if prediction else "Likely to Stay",
        "model_version": MODEL["version"],
    }
