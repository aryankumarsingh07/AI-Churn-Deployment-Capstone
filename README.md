# End-to-End AI Deployment Capstone — Customer Churn Predictor

A complete educational MLOps capstone implementation using FastAPI, Streamlit and Docker.

## Open the live churn predictor

[Open the deployed Customer Churn Predictor](https://churn-predictor-ui-d05t.onrender.com/)
to enter a customer profile and get a churn estimate. No installation or sign-in
is required to use the hosted app. The free host may take a short time to wake
after inactivity. The ZIP also includes `START_HERE.html` with a prominent link
to the live app.

[Open the interactive API documentation](https://ai-churn-deployment-capstone.onrender.com/docs).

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

This repository contains a LogisticRegression model trained from the public,
labeled [UCI Iranian Churn dataset](https://doi.org/10.24432/C5JW3Z). UCI
describes the records as collected from an Iranian telecom company's database.
The dataset has 3,150 rows and is licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); attribution is in
the [data dictionary](DATA_DICTIONARY.md).

The model uses 11 dataset features. It deliberately omits `Status` as a
potentially outcome-adjacent field and omits `Age` because `Age Group` is used.
The fitted scaling values are embedded in `model/model.json`, so inference does
not require a separate preprocessing artifact.

The hold-out report shows accuracy 0.8778, precision 0.5887, recall 0.7374,
F1 0.6547, and ROC-AUC 0.9145 at a threshold selected on a separate validation
partition. These results describe this dataset and split only; they do not
establish performance on another provider or future customers.

If your instructor specifically requires the model from an earlier course
project, this UCI-based model is not a substitute for that exact artifact.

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

### 3. Train/export the UCI model

```bash
python train_model.py
```

This trains from the included UCI CSV and writes the JSON model, metrics,
hold-out predictions, and error analysis under `model/` and `reports/`.
Threshold selection uses only a validation subset of the training partition.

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
  -d '{"call_failure_count":8,"complaints":0,"subscription_length_months":38,"charge_amount_band":0,"seconds_of_use":4370,"frequency_of_use":71,"frequency_of_sms":5,"distinct_called_numbers":17,"age_group":3,"tariff_plan":1,"customer_value":197.64}'
```

Example response:

```json
{
  "churn_probability": 0.082579,
  "prediction": 0,
  "prediction_label": "Likely to Stay",
  "model_version": "churn-logreg-uci-1.0.0"
}
```

## Tests

```bash
pytest -q
```

Tests cover health/readiness, a valid UCI profile, missing and extra fields,
strict type rejection, non-finite values, request-size limits, and dataset
boundary/range validation.

## Examiner walkthrough

1. Open the deployed [Streamlit UI](https://churn-predictor-ui-d05t.onrender.com)
   and submit the default UCI example profile.
2. Open the [interactive API docs](https://ai-churn-deployment-capstone.onrender.com/docs)
   to inspect the `/health`, `/ready`, and `/predict` endpoints.
3. Reproduce the model and UCI hold-out evaluation with `python train_model.py`.
4. Run `python baseline.py` for offline inference checks and `pytest -q` for the
   API validation suite.
5. Review the [UCI hold-out error analysis](reports/uci_error_analysis.md)
   and [data dictionary](DATA_DICTIONARY.md).
6. Watch the [recorded end-to-end demo](demo/churn-predictor-demo.webm).

The evaluation report is limited to this public dataset and split. It should not
be presented as proof of performance on another provider or population.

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
- [x] UCI dataset with CC BY 4.0 attribution
- [x] Hold-out predictions and error analysis
- [x] Public deployment URLs: https://ai-churn-deployment-capstone.onrender.com and https://churn-predictor-ui-d05t.onrender.com
- [x] Demo video: [end-to-end walkthrough](demo/churn-predictor-demo.webm)
- [x] JSON model trained from labeled public churn data
