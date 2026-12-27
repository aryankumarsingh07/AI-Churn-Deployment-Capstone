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
        Explore a model trained on public, labeled telecom churn data.
      </p>
    </header>
    """,
    unsafe_allow_html=True,
)

st.write("### Enter a customer profile")
st.caption(
    "Use the source dataset's units and codes. Inputs are limited to the ranges "
    "observed in that dataset."
)

with st.sidebar:
    st.header("About this model")
    st.markdown(
        "**Prediction flow**  \n"
        "Customer profile → FastAPI validation → logistic regression → result"
    )
    st.info(
        "The model uses labeled records from one Iranian telecom dataset. "
        "Its results have not been validated for other providers or populations."
    )
    st.markdown(
        "[Dataset and license: UCI Iranian Churn](https://doi.org/10.24432/C5JW3Z)"
    )
    st.markdown(f"[Open API documentation]({API_URL}/docs)")
    st.markdown(
        "[View source repository]"
        "(https://github.com/aryankumarsingh07/AI-Churn-Deployment-Capstone)"
    )

with st.form("prediction_form"):
    st.markdown("#### Subscription and plan")
    subscription_left, subscription_right = st.columns(2)
    with subscription_left:
        subscription_length = st.number_input(
            "Subscription length (months)",
            min_value=3,
            max_value=47,
            value=38,
            step=1,
            help="Total months of subscription in the source dataset.",
        )
        charge_amount = st.number_input(
            "Charge amount band",
            min_value=0,
            max_value=10,
            value=0,
            step=1,
            help="Ordinal source code, not a currency amount.",
        )
        tariff_plan = st.selectbox(
            "Tariff plan",
            options=[1, 2],
            index=0,
            format_func=lambda value: (
                "Pay as you go (1)" if value == 1 else "Contract (2)"
            ),
        )
    with subscription_right:
        age_group = st.selectbox(
            "Age group code",
            options=[1, 2, 3, 4, 5],
            index=2,
            format_func=lambda value: f"Group {value}",
            help="Ordinal age-group code used in the UCI dataset.",
        )
        complaints = st.selectbox(
            "Has complaints?",
            options=[0, 1],
            index=0,
            format_func=lambda value: "No" if value == 0 else "Yes",
        )
        call_failures = st.number_input(
            "Call failures",
            min_value=0,
            max_value=36,
            value=8,
            step=1,
        )

    st.markdown("#### Usage profile")
    usage_left, usage_right = st.columns(2)
    with usage_left:
        seconds_of_use = st.number_input(
            "Seconds of use",
            min_value=0,
            max_value=17090,
            value=4370,
            step=100,
            help="Aggregated seconds of use in the dataset's observation period.",
        )
        frequency_of_use = st.number_input(
            "Frequency of use",
            min_value=0,
            max_value=255,
            value=71,
            step=1,
        )
        frequency_of_sms = st.number_input(
            "Frequency of SMS",
            min_value=0,
            max_value=522,
            value=5,
            step=1,
        )
    with usage_right:
        distinct_called_numbers = st.number_input(
            "Distinct called numbers",
            min_value=0,
            max_value=97,
            value=17,
            step=1,
        )
        customer_value = st.number_input(
            "Customer value (dataset units)",
            min_value=0.0,
            max_value=2165.28,
            value=197.64,
            step=1.0,
            format="%.2f",
            help="The dataset's calculated customer-value field; not a USD amount.",
        )

    submitted = st.form_submit_button(
        "Predict churn",
        type="primary",
        use_container_width=True,
    )

if submitted:
    payload = {
        "call_failure_count": int(call_failures),
        "complaints": int(complaints),
        "subscription_length_months": int(subscription_length),
        "charge_amount_band": int(charge_amount),
        "seconds_of_use": int(seconds_of_use),
        "frequency_of_use": int(frequency_of_use),
        "frequency_of_sms": int(frequency_of_sms),
        "distinct_called_numbers": int(distinct_called_numbers),
        "age_group": int(age_group),
        "tariff_plan": int(tariff_plan),
        "customer_value": float(customer_value),
    }
    with st.spinner(
        "Contacting the prediction service. The free API may take a moment to wake up."
    ):
        try:
            response = requests.post(
                f"{API_URL}/predict",
                json=payload,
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
                        "This score reflects one public telecom dataset and is not "
                        "validated for another provider or population."
                    )
else:
    st.info("Fill in the profile fields above to request a prediction.")

with st.expander("How to interpret the result"):
    st.markdown(
        "The probability is the model's estimated score for the supplied values. "
        "The label uses the model's configured decision threshold. This result is "
        "not a guarantee, does not establish causation, and may not generalize to "
        "other providers or populations."
    )
