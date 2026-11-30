
import pandas as pd
from pathlib import Path

input_file = Path("data/raw/01_fund_master.xlsx")
output_file = Path("data/processed/fund_master_cleaned.csv")

df = pd.read_excel(input_file)

original_rows = len(df)

# Clean text columns
text_columns = [
    "fund_house",
    "scheme_name",
    "category",
    "sub_category",
    "plan",
    "benchmark",
    "fund_manager",
    "risk_category",
    "sebi_category_code"
]

for column in text_columns:
    df[column] = df[column].astype("string").str.strip()

# Convert data types
df["amfi_code"] = pd.to_numeric(df["amfi_code"], errors="coerce")
df["launch_date"] = pd.to_datetime(df["launch_date"], errors="coerce")

numeric_columns = [
    "expense_ratio_pct",
    "exit_load_pct",
    "min_sip_amount",
    "min_lumpsum_amount"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Check invalid records
print("Invalid AMFI codes:", df["amfi_code"].isna().sum())
print("Missing launch dates:", df["launch_date"].isna().sum())
print("Duplicate AMFI codes:", df["amfi_code"].duplicated().sum())

# Remove invalid or duplicate primary keys
df = df.dropna(subset=["amfi_code"])
df = df.drop_duplicates(subset=["amfi_code"], keep="first")

# Sort and save
df = df.sort_values("amfi_code").reset_index(drop=True)

output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("\nFUND MASTER CLEANING SUMMARY")
print("----------------------------")
print("Original rows:", original_rows)
print("Cleaned rows:", len(df))
print("Missing values:", df.isnull().sum().sum())
print("Unique AMFI codes:", df["amfi_code"].nunique())
print("Output saved:", output_file)
