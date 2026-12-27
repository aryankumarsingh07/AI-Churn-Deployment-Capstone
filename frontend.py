import math
import os

import requests
import streamlit as st

st.set_page_config(
    page_title="AI Churn Predictor",
    page_icon="📊",
    layout="centered",
)

API_URL = os.getenv("API_URL", "http://localhost:8000").rstrip("/")

st.markdown(
    """
    <style>
    .block-container {
        max-width: 900px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(160deg, #f1f7fb 0%, #ffffff 52%, #f5f8fc 100%);
    }
    [data-testid="stMain"] [data-testid="stHeadingWithActionElements"] h1,
    [data-testid="stMain"] [data-testid="stHeadingWithActionElements"] h2,
    [data-testid="stMain"] [data-testid="stHeadingWithActionElements"] h3 {
        color: #17324b !important;
    }
    [data-testid="stMain"] [data-testid="stCaptionContainer"] p,
    [data-testid="stMain"] [data-testid="stExpander"] p {
        color: #40566a !important;
    }
    [data-testid="stMain"] [data-testid="stWidgetLabel"] p {
        color: #233b50 !important;
    }
    [data-testid="stMain"] [data-testid="stMetricLabel"],
    [data-testid="stMain"] [data-testid="stMetricValue"] {
        color: #17324b !important;
    }
    [data-testid="stMain"] [data-testid="stNumberInput"] input {
        color: #17324b !important;
        background: #ffffff !important;
        border-color: #c7d7e3 !important;
    }
    [data-testid="stMain"] [data-testid="stNumberInput"] button {
        color: #17324b !important;
        background: #f7fafc !important;
    }
    .hero {
        padding: 1.7rem 2rem;
        margin-bottom: 1.25rem;
        border-radius: 22px;
        color: #ffffff;
        background: linear-gradient(115deg, #12304a 0%, #126b78 100%);
        box-shadow: 0 12px 30px rgba(18, 48, 74, 0.16);
    }
    .hero-kicker {
        margin: 0 0 0.4rem;
        color: #b9f1e7;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 0.12em;
    }
    .hero h1 {
        margin: 0;
        color: #ffffff;
        font-size: clamp(1.7rem, 5vw, 2.45rem);
        line-height: 1.15;
    }
    .hero-copy {
        max-width: 42rem;
        margin: 0.7rem 0 0;
        color: #e4f2f6;
        font-size: 1rem;
    }
    [data-testid="stForm"] {
        padding: 1.2rem 1.35rem 1.35rem;
        border: 1px solid #dce7ef;
        border-radius: 18px;
        background: rgba(255, 255, 255, 0.94);
        box-shadow: 0 8px 24px rgba(24, 55, 78, 0.06);
    }
    [data-testid="stFormSubmitButton"] button {
        min-height: 2.8rem;
        border-radius: 10px;
        font-weight: 700;
        color: #ffffff !important;
        background: #0f766e !important;
        border: 1px solid #0f766e !important;
    }
    [data-testid="stFormSubmitButton"] button:hover {
        background: #115e59 !important;
        border-color: #115e59 !important;
    }
    [data-testid="stFormSubmitButton"] button:focus-visible {
        outline: 3px solid #f0ad4e !important;
        outline-offset: 3px;
    }
    .hero h1,
    .hero-kicker,
    .hero-copy {
        color: #ffffff !important;
    }
    [data-testid="stMain"] .hero h1 {
        color: #ffffff !important;
    }
    .hero-kicker {
        color: #b9f1e7 !important;
    }
    @media (max-width: 640px) {
        .block-container {
            padding: 1rem 1rem 2rem;
        }
        .hero {
            padding: 1.35rem;
            border-radius: 16px;
        }
        [data-testid="stForm"] {
            padding: 1rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <header class="hero">
      <p class="hero-kicker">END-TO-END MLOPS CAPSTONE</p>
      <h1>Customer Churn Predictor</h1>
      <p class="hero-copy">
        Explore how a deployed machine-learning model estimates churn from
        customer tenure and monthly charges.
      </p>
    </header>
    """,
    unsafe_allow_html=True,
)

st.write("### Try a customer profile")
st.caption("Enter the two supported features, then request a prediction from the live API.")

with st.sidebar:
    st.header("About this demo")
    st.markdown(
        "**Prediction flow**  \n"
        "Your inputs → FastAPI validation → logistic-regression model → result"
    )
    st.markdown(
        "**Features**  \n"
        "- Tenure: 0–120 months\n"
        "- Monthly charges: $0–$500"
    )
    st.info(
        "Educational demonstration: the current model uses synthetic training "
        "data and only two features. Its score is not a guarantee or a basis for "
        "real customer decisions."
    )
    st.markdown(f"[Open API documentation]({API_URL}/docs)")
    st.markdown(
        "[View source repository]"
        "(https://github.com/aryankumarsingh07/AI-Churn-Deployment-Capstone)"
    )

with st.form("prediction_form"):
    tenure_column, charges_column = st.columns(2)
    with tenure_column:
        tenure = st.number_input(
            "Tenure (months)",
            min_value=0,
            max_value=120,
            value=12,
            step=1,
            help="How many months the customer has been with the provider.",
        )
    with charges_column:
        charges = st.number_input(
            "Monthly charges (USD)",
            min_value=0.0,
            max_value=500.0,
            value=70.0,
            step=1.0,
            format="%.2f",
            help="The customer's current monthly bill in US dollars.",
        )
    submitted = st.form_submit_button(
        "Predict churn",
        type="primary",
        use_container_width=True,
    )

if submitted:
    with st.spinner(
        "Contacting the prediction service. The free API may take a moment to wake up."
    ):
        try:
            response = requests.post(
                f"{API_URL}/predict",
                json={
                    "tenure_months": int(tenure),
                    "monthly_charges_usd": float(charges),
                },
                timeout=(5, 90),
            )
        except requests.RequestException:
            st.error(
                "Could not connect to the prediction API. Please try again in a "
                "moment; if the issue continues, check the API URL and service status."
            )
        else:
            try:
                result = response.json()
            except ValueError:
                result = None

            if not response.ok:
                detail = (
                    result.get("detail", "The API rejected the request.")
                    if isinstance(result, dict)
                    else "The API returned an unreadable error response."
                )
                st.error(f"Prediction service error ({response.status_code}): {detail}")
            elif not isinstance(result, dict):
                st.error("The prediction API returned an invalid response.")
            else:
                probability = result.get("churn_probability")
                prediction = result.get("prediction")
                prediction_label = result.get("prediction_label")
                model_version = result.get("model_version")
                valid_probability = (
                    isinstance(probability, (int, float))
                    and not isinstance(probability, bool)
                    and math.isfinite(probability)
                    and 0 <= probability <= 1
                )
                expected_label = (
                    "Likely to Churn" if prediction == 1 else "Likely to Stay"
                )
                valid_prediction = (
                    isinstance(prediction, int)
                    and not isinstance(prediction, bool)
                    and prediction in (0, 1)
                    and prediction_label == expected_label
                    and isinstance(model_version, str)
                    and bool(model_version.strip())
                )

                if not valid_probability or not valid_prediction:
                    st.error(
                        "The prediction API returned data in an unexpected format. "
                        "Please check the API version."
                    )
                else:
                    st.markdown("### Prediction result")
                    st.metric(
                        "Model-estimated churn probability",
                        f"{probability * 100:.1f}%",
                    )
                    st.progress(
                        int(round(probability * 100)),
                        text="Estimated probability (model score, not certainty)",
                    )
                    if prediction == 1:
                        st.warning(f"**{prediction_label}**")
                    else:
                        st.success(f"**{prediction_label}**")
                    st.caption(f"Model version: `{model_version}`")
                    st.caption(
                        "This educational model was trained on synthetic data; "
                        "the result should not be used to make real customer decisions."
                    )
else:
    st.info("Enter a customer profile above to see a prediction.")

with st.expander("How to interpret the result"):
    st.markdown(
        "The probability is the model's estimated score for the supplied values. "
        "The label is selected using the model's configured decision threshold. "
        "It is not a measure of certainty, does not explain causation, and has "
        "not been validated for real-world customer decisions."
    )
