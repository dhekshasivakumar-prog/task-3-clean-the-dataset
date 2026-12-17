"""Clean the supplied Delinquency Prediction Dataset."""
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent
INPUT = BASE / "input" / "Delinquency_prediction_dataset.xlsx"
OUTPUT = BASE / "output"
OUTPUT.mkdir(exist_ok=True)

# Load source workbook
_df = pd.read_excel(INPUT)
initial_rows, initial_cols = _df.shape

# Remove fully duplicated records (the supplied file currently has none)
df = _df.drop_duplicates().copy()

# Standardize text fields without changing their meaning.
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].map(lambda x: x.strip() if isinstance(x, str) else x)

# Confirmed equivalent employment labels in the supplied data.
if "Employment_Status" in df.columns:
    df["Employment_Status"] = df["Employment_Status"].replace({
        "EMP": "Employed",
        "employed": "Employed",
        "Employed": "Employed",
    })

# Normalize payment-history labels' whitespace/capitalization only.
for col in [f"Month_{i}" for i in range(1, 7) if f"Month_{i}" in df.columns]:
    df[col] = df[col].map(
        lambda x: x.title() if isinstance(x, str) else x
    )

# Impute missing numerical values with the column median.
# This is a baseline cleaning choice; for predictive modeling, fit medians
# on the training split only to avoid data leakage.
missing_before = df.isna().sum()
for col in df.select_dtypes(include="number").columns:
    if df[col].isna().any():
        df[col] = df[col].fillna(df[col].median())

# Flag utilization values above 100%; do not silently cap them because
# these may represent valid over-limit accounts and require business review.
if "Credit_Utilization" in df.columns:
    df["Credit_Utilization_Review_Flag"] = df["Credit_Utilization"] > 1.0

# Save cleaned outputs.
df.to_csv(OUTPUT / "cleaned_delinquency_dataset.csv", index=False)
df.to_excel(OUTPUT / "cleaned_delinquency_dataset.xlsx", index=False)

# Produce a concise audit report.
lines = [
    "DATA CLEANING REPORT",
    "====================",
    f"Input rows: {initial_rows}",
    f"Input columns: {initial_cols}",
    f"Duplicate rows removed: {initial_rows - len(_df.drop_duplicates())}",
    "",
    "Missing values before imputation:",
]
for col, count in missing_before.items():
    if count:
        lines.append(f"- {col}: {count}")
lines += [
    "",
    "Actions performed:",
    "- Removed fully duplicated rows (if any).",
    "- Trimmed whitespace in text columns.",
    "- Standardized EMP/employed/Employed to Employed.",
    "- Standardized monthly payment labels' capitalization.",
    "- Filled missing numeric values with each column's median.",
    "- Added Credit_Utilization_Review_Flag for values above 1.0; original values retained.",
    "",
    f"Output rows: {len(df)}",
    f"Output columns: {len(df.columns)}",
    f"Remaining missing values: {int(df.isna().sum().sum())}",
    "",
    "Important: Median imputation is a baseline. For model training, calculate imputation",
    "values from the training set only. Review utilization values above 100% with the",
    "data owner before deciding whether they are errors or valid over-limit accounts.",
]
(OUTPUT / "cleaning_report.txt").write_text("\n".join(lines), encoding="utf-8")
print("Cleaning complete. Files saved in:", OUTPUT)
print("Rows:", len(df), "Columns:", len(df.columns))
print("Remaining missing values:", int(df.isna().sum().sum()))
