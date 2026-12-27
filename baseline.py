"""Run offline inference checks without starting the API or UI."""
import csv
from pathlib import Path

from app.engine import predict

BASE = Path(__file__).resolve().parent

with (BASE / "data" / "example_requests.csv").open(newline="", encoding="utf-8") as file:
    examples = list(csv.DictReader(file))

for row in examples:
    result = predict(
        int(row["tenure_months"]),
        float(row["monthly_charges_usd"]),
    )
    assert 0 <= result["churn_probability"] <= 1

invalid_inputs = [
    (-1, 60),
    (5, 501),
    (True, 20),
    (3, float("nan")),
    (3, float("inf")),
]
for tenure, charges in invalid_inputs:
    try:
        predict(tenure, charges)
    except ValueError:
        continue
    raise AssertionError(f"Invalid input accepted: {(tenure, charges)!r}")

print(f"Offline inference checks passed for {len(examples)} example requests.")
