import os
import requests
import streamlit as st

st.set_page_config(
    page_title="AI Churn Predictor",
    page_icon="📊",
    layout="centered",
)

API_URL = os.getenv("API_URL", "http://localhost:8000").rstrip("/")

st.title("📊 AI Customer Churn Predictor")
st.caption("End-to-End AI Deployment Capstone")

st.markdown(
    "Enter the customer's current tenure and monthly charges. "
    "The deployed API returns an estimated churn probability."
)

with st.form("prediction_form"):
    tenure = st.number_input(
        "Tenure (months)", min_value=0, max_value=120, value=12, step=1
    )
    charges = st.number_input(
        "Monthly Charges (USD)", min_value=0.0, max_value=500.0,
        value=70.0, step=1.0
    )
    submitted = st.form_submit_button("Predict Churn", use_container_width=True)

if submitted:
    try:
        response = requests.post(
            f"{API_URL}/predict",
            json={
                "tenure_months": int(tenure),
                "monthly_charges_usd": float(charges),
            },
            timeout=10,
        )
        if response.ok:
            result = response.json()
            probability = result["churn_probability"]
            st.metric("Churn Probability", f"{probability * 100:.1f}%")
            if result["prediction"] == 1:
                st.error("Prediction: Likely to Churn")
            else:
                st.success("Prediction: Likely to Stay")
            st.caption(f"Model version: {result['model_version']}")
        else:
            try:
                detail = response.json().get("detail", "Invalid request")
            except Exception:
                detail = response.text
            st.error(f"API error: {detail}")
    except requests.RequestException as exc:
        st.error(
            "Could not connect to the FastAPI backend. "
            "Make sure the API is running and API_URL is correct."
        )
