# Task 3 – Clean the Dataset

A reproducible Python project for cleaning the supplied Delinquency Prediction Dataset.

## Project structure

- `input/Delinquency_prediction_dataset.xlsx` – original dataset
- `clean_dataset.py` – cleaning script
- `output/cleaned_delinquency_dataset.csv` – cleaned CSV
- `output/cleaned_delinquency_dataset.xlsx` – cleaned Excel workbook
- `output/cleaning_report.txt` – summary of cleaning steps and checks

## Requirements

- Python 3.9+
- pandas
- openpyxl

## Run in VS Code / terminal

```bash
pip install -r requirements.txt
python clean_dataset.py
```

## Cleaning performed

1. Checks and removes fully duplicated rows.
2. Trims leading/trailing spaces in text columns.
3. Standardizes `EMP`, `employed`, and `Employed` as `Employed`.
4. Standardizes the capitalization of monthly payment-history labels.
5. Fills missing numeric values with the respective column median.
6. Adds `Credit_Utilization_Review_Flag` for values above 1.0 while preserving the original values for review.

## Notes

The supplied data has 500 records and 19 original columns. Missing values are present in `Income`, `Credit_Score`, and `Loan_Balance`. No duplicate rows were found in the source workbook. Values of credit utilization above 1.0 are flagged, not automatically capped, because they may represent valid over-limit accounts. For a predictive modeling workflow, fit imputation values on the training split only to avoid data leakage.
