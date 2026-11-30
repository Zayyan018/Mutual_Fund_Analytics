
import pandas as pd
from pathlib import Path

input_file = Path("data/raw/_monthly_sip_inflows (1).xlsx")
output_file = Path("data/processed/monthly_sip_inflows_cleaned.csv")

df = pd.read_excel(input_file)
original_rows = len(df)

# Convert month
df["month"] = pd.to_datetime(
    df["month"], format="%Y-%m", errors="coerce"
)

# Convert numeric columns
numeric_columns = [
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore",
    "yoy_growth_pct"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove rows with invalid essential fields.
# yoy_growth_pct is optional and can remain missing.
required_columns = [
    "month",
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore"
]

df = df.dropna(subset=required_columns)

# Validate non-negative business metrics
df = df[
    (df["sip_inflow_crore"] >= 0) &
    (df["active_sip_accounts_crore"] >= 0) &
    (df["new_sip_accounts_lakh"] >= 0) &
    (df["sip_aum_lakh_crore"] >= 0)
]

df = df.drop_duplicates(subset=["month"], keep="last")
df = df.sort_values("month").reset_index(drop=True)

output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("MONTHLY SIP CLEANING SUMMARY")
print("----------------------------")
print("Original rows:", original_rows)
print("Cleaned rows:", len(df))
print("Missing values:")
print(df.isnull().sum())
print("Duplicate months:", df.duplicated(subset=["month"]).sum())
print("Output saved:", output_file)
