"""Train and export a JSON logistic-regression model from the UCI churn data."""
import csv
import json
import re
from pathlib import Path

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

FEATURE_COLUMNS = {
    "call_failure_count": "Call Failure",
    "complaints": "Complains",
    "subscription_length_months": "Subscription Length",
    "charge_amount_band": "Charge Amount",
    "seconds_of_use": "Seconds of Use",
    "frequency_of_use": "Frequency of use",
    "frequency_of_sms": "Frequency of SMS",
    "distinct_called_numbers": "Distinct Called Numbers",
    "age_group": "Age Group",
    "tariff_plan": "Tariff Plan",
    "customer_value": "Customer Value",
}
TARGET_COLUMN = "Churn"
RANDOM_STATE = 42
TEST_SIZE = 0.2
VALIDATION_SIZE = 0.2
DATASET_URL = "https://doi.org/10.24432/C5JW3Z"
DATASET_NAME = "UCI Iranian Churn"
DATASET_LICENSE = "CC BY 4.0"


def normalize_column(name: str) -> str:
    return re.sub(r"\s+", " ", name.strip())


def load_dataset(path: Path) -> tuple[np.ndarray, np.ndarray]:
    if not path.is_file():
        raise FileNotFoundError(f"UCI churn data file not found: {path}")

    with path.open(newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames is None:
            raise ValueError(f"UCI churn data file has no header: {path}")

        normalized_names = {
            original: normalize_column(original) for original in reader.fieldnames
        }
        source_to_original = {
            normalized: original for original, normalized in normalized_names.items()
        }
        required_columns = [*FEATURE_COLUMNS.values(), TARGET_COLUMN]
        missing_columns = [
            column for column in required_columns if column not in source_to_original
        ]
        if missing_columns:
            raise ValueError(f"UCI churn data is missing columns: {missing_columns}")

        features = []
        targets = []
        for row_number, row in enumerate(reader, start=2):
            normalized_row = {
                normalized_names[original]: value
                for original, value in row.items()
                if original is not None
            }
            try:
                feature_row = [
                    float(normalized_row[source_column])
                    for source_column in FEATURE_COLUMNS.values()
                ]
                target = int(normalized_row[TARGET_COLUMN])
            except (KeyError, TypeError, ValueError) as exc:
                raise ValueError(
                    f"Invalid or missing numeric data on CSV row {row_number}"
                ) from exc

            if not all(np.isfinite(feature_row)) or target not in (0, 1):
                raise ValueError(f"Invalid value on CSV row {row_number}")
            features.append(feature_row)
            targets.append(target)

    if not features:
        raise ValueError("UCI churn data file contains no records")
    return np.asarray(features, dtype=float), np.asarray(targets, dtype=int)


def main() -> None:
    root = Path(__file__).resolve().parent
    data_path = root / "data" / "uci_iranian_churn.csv"
    X, y = load_dataset(data_path)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=y,
    )

    X_fit, X_validation, y_fit, y_validation = train_test_split(
        X_train,
        y_train,
        test_size=VALIDATION_SIZE,
        random_state=RANDOM_STATE + 1,
        stratify=y_train,
    )
    scaler = StandardScaler()
    X_fit_scaled = scaler.fit_transform(X_fit)

    validation_model = LogisticRegression(random_state=RANDOM_STATE, max_iter=2000)
    validation_model.fit(X_fit_scaled, y_fit)
    validation_scores = validation_model.predict_proba(
        scaler.transform(X_validation)
    )[:, 1]
    threshold_candidates = []
    for candidate in np.linspace(0.05, 0.95, 181):
        validation_predictions = (validation_scores >= candidate).astype(int)
        threshold_candidates.append(
            (
                f1_score(y_validation, validation_predictions, zero_division=0),
                recall_score(y_validation, validation_predictions, zero_division=0),
                precision_score(y_validation, validation_predictions, zero_division=0),
                float(candidate),
            )
        )
    threshold = max(threshold_candidates)[3]

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    model = LogisticRegression(random_state=RANDOM_STATE, max_iter=2000)
    model.fit(X_train_scaled, y_train)

    scores = model.predict_proba(X_test_scaled)[:, 1]
    predicted = (scores >= threshold).astype(int)
    metrics = {
        "accuracy": round(float(accuracy_score(y_test, predicted)), 4),
        "precision": round(float(precision_score(y_test, predicted, zero_division=0)), 4),
        "recall": round(float(recall_score(y_test, predicted, zero_division=0)), 4),
        "f1": round(float(f1_score(y_test, predicted, zero_division=0)), 4),
        "roc_auc": round(float(roc_auc_score(y_test, scores)), 4),
        "threshold": threshold,
        "test_rows": int(len(y_test)),
    }

    model_path = root / "model" / "model.json"
    model_path.parent.mkdir(exist_ok=True)
    artifact = {
        "version": "churn-logreg-uci-1.0.0",
        "model_type": "LogisticRegression",
        "features": list(FEATURE_COLUMNS),
        "feature_ranges": {
            name: [float(X[:, index].min()), float(X[:, index].max())]
            for index, name in enumerate(FEATURE_COLUMNS)
        },
        "mean": scaler.mean_.tolist(),
        "scale": scaler.scale_.tolist(),
        "weights": model.coef_[0].tolist(),
        "bias": float(model.intercept_[0]),
        "threshold": threshold,
        "training": {
            "dataset": DATASET_NAME,
            "source": DATASET_URL,
            "license": DATASET_LICENSE,
            "records": int(len(y)),
            "target": TARGET_COLUMN,
            "excluded_columns": {
                "Status": "Excluded to avoid a potentially outcome-adjacent signal.",
                "Age": "Excluded because Age Group is retained instead.",
            },
            "random_state": RANDOM_STATE,
            "test_size": TEST_SIZE,
            "validation_size": VALIDATION_SIZE,
            "threshold_selection": (
                "Maximum validation F1, with ties broken by recall, precision, "
                "then higher threshold."
            ),
            "test_rows": int(len(y_test)),
        },
    }
    model_path.write_text(json.dumps(artifact, indent=2), encoding="utf-8")

    reports_dir = root / "reports"
    reports_dir.mkdir(exist_ok=True)
    predictions_path = reports_dir / "uci_test_predictions.csv"
    with predictions_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                *FEATURE_COLUMNS,
                "actual_churn",
                "predicted_churn_probability",
                "predicted_churn",
                "correct",
            ],
        )
        writer.writeheader()
        for features, actual, score, label in zip(X_test, y_test, scores, predicted):
            row = {
                name: int(value) if name != "customer_value" else round(float(value), 2)
                for name, value in zip(FEATURE_COLUMNS, features)
            }
            row.update(
                {
                    "actual_churn": int(actual),
                    "predicted_churn_probability": round(float(score), 6),
                    "predicted_churn": int(label),
                    "correct": int(actual == label),
                }
            )
            writer.writerow(row)

    true_negative, false_positive, false_negative, true_positive = (
        confusion_matrix(y_test, predicted, labels=[0, 1]).ravel()
    )
    report = f"""# UCI Iranian Churn hold-out error analysis

This evaluation uses the public UCI Iranian Churn dataset. It is a single
stratified random hold-out evaluation, not proof of performance on another
telecom provider or future customers.

- Source: [UCI Machine Learning Repository]({DATASET_URL})
- License: {DATASET_LICENSE}
- Dataset records: {len(y)}
- Target counts: non-churn {int((y == 0).sum())}, churn {int((y == 1).sum())}
- Hold-out rows: {len(y_test)}
- True negatives: {true_negative}
- False positives: {false_positive}
- False negatives: {false_negative}
- True positives: {true_positive}
- Accuracy: {metrics["accuracy"]}
- Precision: {metrics["precision"]}
- Recall: {metrics["recall"]}
- F1: {metrics["f1"]}
- ROC-AUC: {metrics["roc_auc"]}
- Decision threshold: {threshold:.3f}, selected by maximum validation F1

The outer split is stratified with random seed {RANDOM_STATE}. Threshold selection
uses only a validation partition carved from the training split; the held-out test
set is not used to select it. The final scaler is fit on the full training split.
`Status` is excluded as potentially outcome-adjacent;
`Age` is excluded because the dataset also provides `Age Group`. The remaining
features and fitted scaling values are embedded in `model/model.json`.
"""
    (reports_dir / "uci_error_analysis.md").write_text(report, encoding="utf-8")
    (root / "model" / "metrics.json").write_text(
        json.dumps(metrics, indent=2), encoding="utf-8"
    )

    print(f"JSON model exported to {model_path.relative_to(root)}")
    print(f"UCI hold-out report exported to {predictions_path.relative_to(root)}")
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
