# End-to-End AI Deployment Capstone — Customer Churn Predictor

A complete educational MLOps capstone implementation using FastAPI, Streamlit and Docker.

## Architecture

Streamlit UI → FastAPI REST API → validation/preprocessing → logistic-regression model → JSON prediction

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
  "churn_probability": 0.0,
  "prediction": 0,
  "prediction_label": "Likely to Stay",
  "model_version": "churn-logreg-1.0.0"
}
```

## Tests

```bash
pytest -q
```

Tests cover health/readiness, valid prediction, missing fields, extra fields, strict string rejection and boundary/range validation.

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

A public cloud account and deployment action are intentionally not embedded in this project.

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

The API provides `/health`, `/ready`, `/predict`, and `/docs`. The root path `/` redirects to the interactive API docs.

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
- [ ] Student's final public deployment URL
- [ ] Demo video
- [ ] Student's previously trained model, if required by instructor
