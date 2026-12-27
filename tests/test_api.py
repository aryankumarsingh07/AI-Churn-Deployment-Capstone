import json

from fastapi.testclient import TestClient

from app.engine import MODEL
from app.main import app

client = TestClient(app)
VALID_INPUT = {
    "call_failure_count": 8,
    "complaints": 0,
    "subscription_length_months": 38,
    "charge_amount_band": 0,
    "seconds_of_use": 4370,
    "frequency_of_use": 71,
    "frequency_of_sms": 5,
    "distinct_called_numbers": 17,
    "age_group": 3,
    "tariff_plan": 1,
    "customer_value": 197.64,
}
LIKELY_CHURN_INPUT = {
    "call_failure_count": 0,
    "complaints": 0,
    "subscription_length_months": 36,
    "charge_amount_band": 0,
    "seconds_of_use": 0,
    "frequency_of_use": 0,
    "frequency_of_sms": 25,
    "distinct_called_numbers": 0,
    "age_group": 2,
    "tariff_plan": 1,
    "customer_value": 112.5,
}


def test_root_redirects_to_api_docs():
    response = client.get("/", follow_redirects=False)
    assert response.status_code == 307
    assert response.headers["location"] == "/docs"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "model_version": MODEL["version"],
    }


def test_ready():
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.json() == {
        "status": "ready",
        "model_version": MODEL["version"],
    }


def test_predict_valid_uci_profile():
    response = client.post("/predict", json=VALID_INPUT)
    assert response.status_code == 200
    body = response.json()
    assert 0 <= body["churn_probability"] <= 1
    assert body["prediction"] in (0, 1)
    assert body["model_version"] == MODEL["version"]


def test_predict_churn_profile():
    response = client.post("/predict", json=LIKELY_CHURN_INPUT)
    assert response.status_code == 200
    body = response.json()
    assert body["prediction"] == 1
    assert body["prediction_label"] == "Likely to Churn"


def test_missing_feature_rejected():
    payload = VALID_INPUT.copy()
    del payload["subscription_length_months"]
    response = client.post("/predict", json=payload)
    assert response.status_code == 422


def test_extra_feature_rejected():
    payload = {**VALID_INPUT, "unexpected": 1}
    response = client.post("/predict", json=payload)
    assert response.status_code == 422


def test_string_input_rejected():
    payload = {**VALID_INPUT, "call_failure_count": "8"}
    response = client.post("/predict", json=payload)
    assert response.status_code == 422


def test_boolean_integer_rejected():
    payload = {**VALID_INPUT, "complaints": True}
    response = client.post("/predict", json=payload)
    assert response.status_code == 422


def test_dataset_boundary_values_accepted():
    payload = {
        "call_failure_count": 36,
        "complaints": 1,
        "subscription_length_months": 47,
        "charge_amount_band": 10,
        "seconds_of_use": 17090,
        "frequency_of_use": 255,
        "frequency_of_sms": 522,
        "distinct_called_numbers": 97,
        "age_group": 5,
        "tariff_plan": 2,
        "customer_value": 2165.28,
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 200


def test_out_of_dataset_range_rejected():
    payload = {**VALID_INPUT, "subscription_length_months": 48}
    response = client.post("/predict", json=payload)
    assert response.status_code == 422


def test_non_finite_customer_value_rejected_without_echo():
    for value in ("Infinity", "NaN"):
        payload = {**VALID_INPUT, "customer_value": value}
        content = json.dumps(payload).replace(f'"{value}"', value)
        response = client.post(
            "/predict",
            content=content,
            headers={"Content-Type": "application/json"},
        )
        assert response.status_code == 422
        assert value not in response.text


def test_oversized_request_rejected():
    payload = b'{"padding":"' + b"x" * (16 * 1024) + b'"}'
    response = client.post(
        "/predict",
        content=payload,
        headers={"Content-Type": "application/json"},
    )
    assert response.status_code == 413
    assert response.json()["detail"] == "Request body too large"
