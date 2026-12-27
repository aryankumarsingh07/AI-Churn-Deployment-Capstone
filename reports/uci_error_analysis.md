# UCI Iranian Churn hold-out error analysis

This evaluation uses the public UCI Iranian Churn dataset. It is a single
stratified random hold-out evaluation, not proof of performance on another
telecom provider or future customers.

- Source: [UCI Machine Learning Repository](https://doi.org/10.24432/C5JW3Z)
- License: CC BY 4.0
- Dataset records: 3150
- Target counts: non-churn 2655, churn 495
- Hold-out rows: 630
- True negatives: 480
- False positives: 51
- False negatives: 26
- True positives: 73
- Accuracy: 0.8778
- Precision: 0.5887
- Recall: 0.7374
- F1: 0.6547
- ROC-AUC: 0.9145
- Decision threshold: 0.300, selected by maximum validation F1

The outer split is stratified with random seed 42. Threshold selection
uses only a validation partition carved from the training split; the held-out test
set is not used to select it. The final scaler is fit on the full training split.
`Status` is excluded as potentially outcome-adjacent;
`Age` is excluded because the dataset also provides `Age Group`. The remaining
features and fitted scaling values are embedded in `model/model.json`.
