
import pandas as pd
from pathlib import Path

input_file = Path("data/raw/_investor_transactions (1).csv.xlsx")
output_file = Path("data/processed/investor_transactions_cleaned.csv")

df = pd.read_excel(input_file)
original_rows = len(df)

# Standardise text columns
text_columns = [
    "investor_id", "transaction_type", "state", "city",
    "city_tier", "age_group", "gender", "payment_mode", "kyc_status"
]

for column in text_columns:
    df[column] = df[column].astype("string").str.strip()

# Standardise transaction types

df["transaction_type"] = (
    df["transaction_type"]
    .astype(str)
    .str.strip()
    .str.lower()
    .map({
        "sip": "SIP",
        "lumpsum": "Lumpsum",
        "redemption": "Redemption"
    })
)

# Remove invalid essential records
required = [
    "investor_id", "transaction_date", "amfi_code",
    "transaction_type", "amount_inr", "kyc_status"
]

df = df.dropna(subset=required)
df = df[df["amount_inr"] > 0]

# Validate allowed values
df = df[df["transaction_type"].isin(
    ["SIP", "Lumpsum", "Redemption"]
)]
df = df[df["kyc_status"].isin(["Verified", "Pending"])]

# Sort and save
df = df.sort_values("transaction_date").reset_index(drop=True)

output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("TRANSACTION CLEANING SUMMARY")
print("----------------------------")
print("Original rows:", original_rows)
print("Cleaned rows:", len(df))
print("Transaction types:")
print(df["transaction_type"].value_counts())
print("\nKYC statuses:")
print(df["kyc_status"].value_counts())
print("\nMissing values:", df.isnull().sum().sum())
print("Output saved:", output_file)
