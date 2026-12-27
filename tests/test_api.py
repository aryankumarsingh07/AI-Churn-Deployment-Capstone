from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root_redirects_to_api_docs():
    response = client.get("/", follow_redirects=False)
    assert response.status_code == 307
    assert response.headers["location"] == "/docs"

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_ready():
    r = client.get("/ready")
    assert r.status_code == 200
    assert r.json()["status"] == "ready"

def test_predict_valid():
    r = client.post(
        "/predict",
        json={"tenure_months": 12, "monthly_charges_usd": 70}
    )
    assert r.status_code == 200
    body = r.json()
    assert 0 <= body["churn_probability"] <= 1
    assert body["prediction"] in (0, 1)
    assert "model_version" in body

def test_missing_key():
    r = client.post("/predict", json={"tenure_months": 12})
    assert r.status_code == 422

def test_extra_key():
    r = client.post(
        "/predict",
        json={
            "tenure_months": 12,
            "monthly_charges_usd": 70,
            "unexpected": 1
        }
    )
    assert r.status_code == 422

def test_string_input_rejected():
    r = client.post(
        "/predict",
        json={"tenure_months": "12", "monthly_charges_usd": 70}
    )
    assert r.status_code == 422

def test_boundary_values():
    r = client.post(
        "/predict",
        json={"tenure_months": 0, "monthly_charges_usd": 500}
    )
    assert r.status_code == 200

def test_out_of_range():
    r = client.post(
        "/predict",
        json={"tenure_months": 121, "monthly_charges_usd": 70}
    )
    assert r.status_code == 422

def test_non_finite_charge_rejected():
    for value in ("Infinity", "NaN"):
        response = client.post(
            "/predict",
            content=(
                '{"tenure_months":12,"monthly_charges_usd":'
                f"{value}"
                "}"
            ),
            headers={"Content-Type": "application/json"},
        )
        assert response.status_code == 422
        assert value not in response.text

def test_oversized_request_rejected():
    payload = (
        b'{"tenure_months":12,"monthly_charges_usd":70,"padding":"'
        + b"x" * (16 * 1024)
        + b'"}'
    )
    response = client.post(
        "/predict",
        content=payload,
        headers={"Content-Type": "application/json"},
    )
    assert response.status_code == 413
    assert response.json()["detail"] == "Request body too large"
