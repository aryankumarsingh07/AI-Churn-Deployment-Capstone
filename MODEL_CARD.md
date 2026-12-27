# Model Card

## Model

Logistic regression exported as a transparent JSON inference artifact.

## Intended use

Educational demonstration of a churn classification service. The model is not
validated for operational decisions, customer treatment, or use outside the
dataset population.

## Training data

- Dataset: [UCI Iranian Churn](https://doi.org/10.24432/C5JW3Z)
- License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- UCI describes the 3,150 records as collected from an Iranian telecom company's
  database. Target counts: 2,655 non-churn and 495 churn.
- Eleven features are used. `Status` is excluded as potentially
  outcome-adjacent; `Age` is excluded because `Age Group` is retained.
- The outer split is stratified 80/20 with random seed 42. A validation subset
  of the training portion selects the classification threshold by F1. The scaler
  is fit on the training portion and its values are embedded in `model/model.json`.

## Evaluation

Metrics on the untouched 630-row test partition at threshold 0.3:

- Accuracy: 0.8778
- Precision: 0.5887
- Recall: 0.7374
- F1: 0.6547
- ROC-AUC: 0.9145
- Confusion counts: TN 480, FP 51, FN 26, TP 73

See [the hold-out error analysis](reports/uci_error_analysis.md) for details.

## Limitations

These metrics describe one split of one dataset and do not establish
generalization to another provider, time period, or population. Threshold
selection trades precision for recall. The result is a model estimate, not
certainty or causation.

## Attribution

Iranian Churn [Dataset]. (2020). UCI Machine Learning Repository.
https://doi.org/10.24432/C5JW3Z. Licensed under CC BY 4.0.
