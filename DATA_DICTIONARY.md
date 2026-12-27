# Data Dictionary

## Dataset and attribution

The project includes the UCI [Iranian Churn dataset](https://doi.org/10.24432/C5JW3Z).
UCI describes it as records collected from an Iranian telecom company's database.
The source dataset is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
The CSV is included as `data/uci_iranian_churn.csv`; its source column names and
values are kept unchanged. The model pipeline maps selected source columns to
the API fields below.

## Model input features

| API feature | Source column | Type | Observed range | Meaning |
|---|---|---|---:|---|
| `call_failure_count` | Call Failure | integer | 0–36 | Number of call failures |
| `complaints` | Complains | integer | 0–1 | Complaint indicator |
| `subscription_length_months` | Subscription Length | integer | 3–47 | Subscription length in months |
| `charge_amount_band` | Charge Amount | integer | 0–10 | Ordinal charge band; not currency |
| `seconds_of_use` | Seconds of Use | integer | 0–17,090 | Aggregated usage seconds |
| `frequency_of_use` | Frequency of use | integer | 0–255 | Usage frequency |
| `frequency_of_sms` | Frequency of SMS | integer | 0–522 | SMS frequency |
| `distinct_called_numbers` | Distinct Called Numbers | integer | 0–97 | Count of distinct called numbers |
| `age_group` | Age Group | integer | 1–5 | Ordinal age-group code |
| `tariff_plan` | Tariff Plan | integer | 1–2 | 1: pay as you go; 2: contract |
| `customer_value` | Customer Value | float | 0–2,165.28 | Dataset-calculated value; not USD |

The ranges above are the minimum and maximum observed in this dataset and are
used for API validation. They are not universal telecom business limits.

## Target

`Churn` is the dataset's binary target: 1 means churn and 0 means non-churn.
The dataset description says the target represents customer state at the end of
12 months, while other attributes are aggregated from the first 9 months.

## Excluded source columns

- `Status` is omitted because it may be too close to the churn outcome and could
  act as an outcome-adjacent signal.
- `Age` is omitted because `Age Group` is retained instead.

## Training and evaluation

- Dataset size: 3,150 rows; 495 churn and 2,655 non-churn labels.
- `train_model.py` uses an 80/20 stratified train/test split with random seed 42.
- A validation subset carved from the training partition selects the decision
  threshold by F1; the test set is not used for threshold selection.
- The scaler is fit on the training data only. Its values are embedded in
  `model/model.json`; there is no separate preprocessing artifact.
- `reports/uci_test_predictions.csv` and
  `reports/uci_error_analysis.md` contain hold-out predictions and metrics.
- Results describe this dataset and split only. They are not a guarantee of
  performance on another provider or future customers.
