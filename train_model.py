"""Train the educational synthetic churn model and export a JSON artifact.

Replace this with the training pipeline from your previous churn project
when you have the real trained artifact and exact preprocessing.
"""
import json
from pathlib import Path
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

rng = np.random.default_rng(42)
n = 2500
tenure = rng.integers(1, 121, size=n)
charges = np.clip(rng.normal(72, 28, size=n), 20, 180)
logit = -1.8 - 0.028 * tenure + 0.028 * charges + rng.normal(0, 0.8, size=n)
probability = 1 / (1 + np.exp(-logit))
y = (rng.random(n) < probability).astype(int)

X = np.column_stack([tenure, charges])
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = LogisticRegression(random_state=42, max_iter=1000)
model.fit(X_train_scaled, y_train)

scores = model.predict_proba(X_test_scaled)[:, 1]
pred = (scores >= 0.5).astype(int)

metrics = {
    "accuracy": round(float(accuracy_score(y_test, pred)), 4),
    "precision": round(float(precision_score(y_test, pred, zero_division=0)), 4),
    "recall": round(float(recall_score(y_test, pred, zero_division=0)), 4),
    "f1": round(float(f1_score(y_test, pred, zero_division=0)), 4),
    "roc_auc": round(float(roc_auc_score(y_test, scores)), 4),
}

root = Path(__file__).resolve().parent
(root / "model").mkdir(exist_ok=True)

artifact = {
    "version": "churn-logreg-1.0.0",
    "model_type": "LogisticRegression",
    "features": ["tenure_months", "monthly_charges_usd"],
    "mean": scaler.mean_.tolist(),
    "scale": scaler.scale_.tolist(),
    "weights": model.coef_[0].tolist(),
    "bias": float(model.intercept_[0]),
    "threshold": 0.5,
    "training": {
        "dataset": "synthetic educational data",
        "samples": n,
        "random_state": 42,
        "test_size": 0.2,
    },
}

(root / "model" / "model.json").write_text(json.dumps(artifact, indent=2))
(root / "model" / "metrics.json").write_text(json.dumps(metrics, indent=2))

print("Model exported to model/model.json")
print(json.dumps(metrics, indent=2))
