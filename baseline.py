"""Run offline inference checks against examples from the UCI churn dataset."""
import csv
from pathlib import Path

from app.engine import MODEL, predict

BASE = Path(__file__).resolve().parent

with (BASE / "data" / "example_requests.csv").open(
    newline="", encoding="utf-8"
) as file:
    examples = list(csv.DictReader(file))

for row in examples:
    features = {
        name: float(row[name]) if name == "customer_value" else int(row[name])
        for name in MODEL["features"]
    }
    result = predict(features)
    assert 0 <= result["churn_probability"] <= 1
    assert result["prediction"] in (0, 1)

invalid_features = []
valid_example = {
    name: float(examples[0][name]) if name == "customer_value" else int(examples[0][name])
    for name in MODEL["features"]
}

out_of_range = valid_example.copy()
out_of_range["call_failure_count"] = -1
invalid_features.append(out_of_range)

non_finite = valid_example.copy()
non_finite["customer_value"] = float("inf")
invalid_features.append(non_finite)

boolean_integer = valid_example.copy()
boolean_integer["complaints"] = True
invalid_features.append(boolean_integer)

for features in invalid_features:
    try:
        predict(features)
    except ValueError:
        continue
    raise AssertionError(f"Invalid input accepted: {features!r}")

print(f"Offline inference checks passed for {len(examples)} UCI examples.")
