# End-to-End AI Deployment Capstone — Customer Churn Predictor

A complete educational MLOps capstone implementation using FastAPI, Streamlit and Docker.

## Architecture

Streamlit UI → FastAPI REST API → validation/preprocessing → logistic-regression model → JSON prediction

```mermaid
flowchart LR
    user[User or examiner] --> ui[Streamlit interface]
    ui -->|POST /predict| api[FastAPI service]
    api --> validation[Pydantic input validation]
    validation --> engine[Inference and range checks]
    engine --> artifact[Logistic regression model artifact]
    artifact --> engine
    engine --> api
    api -->|Prediction JSON| ui
```

The interface includes field guidance, connection/error feedback, a readable
probability display, and an explanation of the model's limitations. The API
docs are available at `/docs`.

## Current model

This repository contains a **real LogisticRegression model trained on synthetic educational data** and exported as a transparent JSON artifact. It is included so the project runs immediately.

**For final submission, replace it with the previously trained churn model required by your course if you have one. Do not present the synthetic model or its metrics as real customer performance.**

## Features

- `tenure_months`
- `monthly_charges_usd`

## Run locally

### 1. Create environment

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

### 2. Install

```bash
pip install -r requirements.txt
```

### 3. Train/export the educational model

```bash
python train_model.py
```

This also writes synthetic hold-out predictions and an explicitly labeled
synthetic error analysis under `reports/`. These are educational artifacts, not
real-customer evaluation results.

Run the offline smoke checks without starting a server:

```bash
python baseline.py
```

### 4. Start API

```bash
python -m uvicorn app.main:app --reload --port 8000
```

API docs: http://localhost:8000/docs

Health: http://localhost:8000/health

### 5. Start frontend in another terminal

```bash
streamlit run frontend.py
```

Open the URL shown by Streamlit, usually http://localhost:8501.

## API example

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"tenure_months":12,"monthly_charges_usd":70}'
```

Example response:

```json
{
  "churn_probability": 0.471024,
  "prediction": 0,
  "prediction_label": "Likely to Stay",
  "model_version": "churn-logreg-1.0.0"
}
```

## Tests

```bash
pytest -q
```

Tests cover health/readiness, valid prediction, missing fields, extra fields,
strict string rejection, non-finite values, request-size limits, and
boundary/range validation.

## Examiner walkthrough

1. Open the deployed [Streamlit UI](https://churn-predictor-ui-d05t.onrender.com)
   and submit the example profile (12 months, $70/month).
2. Open the [interactive API docs](https://ai-churn-deployment-capstone.onrender.com/docs)
   to inspect the `/health`, `/ready`, and `/predict` endpoints.
3. Reproduce the model and synthetic evaluation artifacts with
   `python train_model.py`.
4. Run `python baseline.py` for offline inference checks and `pytest -q` for the
   API validation suite.
5. Review the [synthetic hold-out error analysis](reports/synthetic_error_analysis.md)
   and [data dictionary](DATA_DICTIONARY.md).
6. Watch the [recorded end-to-end demo](demo/churn-predictor-demo.webm).

The evaluation report is deliberately labeled synthetic. Replace the
educational training data with representative labeled data before claiming
real-world performance.

## Docker

API only:

```bash
docker build -t churn-api .
docker run --rm -p 8000:8000 churn-api
```

API + frontend:

```bash
docker compose up --build
```

Then open:
- API: http://localhost:8000/docs
- Frontend: http://localhost:8501

## Deployment

The API container is cloud-ready. Deploy the Dockerfile to a service such as Render, Railway or Google Cloud Run. Deploy the Streamlit frontend separately and set:

`API_URL=https://YOUR-API-URL`

Currently deployed:

- API: https://ai-churn-deployment-capstone.onrender.com
- API docs: https://ai-churn-deployment-capstone.onrender.com/docs
- Streamlit UI: https://churn-predictor-ui-d05t.onrender.com

Both services are on Render's free tier; they may spin down when idle, so the
first request after inactivity can be delayed.

### Free deployment on Render

The API and Streamlit UI can run as two Render free web services from this repository.

1. Push the repository to GitHub.
2. Create a Render Web Service from the repository using `Dockerfile`; deploy the API.
3. Create a second Render Web Service from the same repository using `Dockerfile.ui`.
4. Select the **Free** instance type for both services.
5. In the UI service, set the environment variable `API_URL` to the API service URL.
6. Deploy the UI service.

```text
API_URL=https://YOUR-RENDER-API-URL
```

The API provides `/health`, `/ready`, `/predict`, and `/docs`. The root path `/`
redirects to the interactive API docs. Request bodies are limited to 16 KiB.

Streamlit Community Cloud is also an option for the UI: deploy `frontend.py` from GitHub and set the same `API_URL` in the app settings.

## Deliverables checklist

- [x] Model artifact
- [x] FastAPI backend
- [x] `/health`
- [x] `/ready`
- [x] `/predict`
- [x] Pydantic validation
- [x] Streamlit frontend
- [x] Automated tests
- [x] Dockerfile
- [x] Docker Compose
- [x] Requirements
- [x] Model card
- [x] Data dictionary
- [x] Public deployment URLs: https://ai-churn-deployment-capstone.onrender.com and https://churn-predictor-ui-d05t.onrender.com
- [x] Demo video: [end-to-end walkthrough](demo/churn-predictor-demo.webm)
- [ ] Student's previously trained model, if required by instructor
