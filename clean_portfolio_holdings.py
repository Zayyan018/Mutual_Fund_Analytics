
import pandas as pd
from pathlib import Path

input_file = Path("data/raw/_portfolio_holdings (1).csv.xlsx")
output_file = Path("data/processed/portfolio_holdings_cleaned.csv")

df = pd.read_excel(input_file)
original_rows = len(df)

# Standardise text columns
text_columns = ["stock_symbol", "stock_name", "sector"]

for column in text_columns:
    df[column] = df[column].astype("string").str.strip()

# Convert data types
df["amfi_code"] = pd.to_numeric(df["amfi_code"], errors="coerce")
df["weight_pct"] = pd.to_numeric(df["weight_pct"], errors="coerce")
df["market_value_cr"] = pd.to_numeric(df["market_value_cr"], errors="coerce")
df["current_price_inr"] = pd.to_numeric(
    df["current_price_inr"], errors="coerce"
)
df["portfolio_date"] = pd.to_datetime(
    df["portfolio_date"], errors="coerce"
)

# Remove records with missing essential fields
required_columns = [
    "amfi_code", "stock_symbol", "stock_name", "sector",
    "weight_pct", "market_value_cr",
    "current_price_inr", "portfolio_date"
]

df = df.dropna(subset=required_columns)

# Validate numerical values
df = df[
    (df["weight_pct"] > 0) &
    (df["weight_pct"] <= 100) &
    (df["market_value_cr"] > 0) &
    (df["current_price_inr"] > 0)
]

# Remove duplicate holdings
df = df.drop_duplicates(
    subset=["amfi_code", "stock_symbol", "portfolio_date"],
    keep="last"
)

# Sort records
df = df.sort_values(
    ["amfi_code", "portfolio_date", "stock_symbol"]
).reset_index(drop=True)

output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("PORTFOLIO HOLDINGS CLEANING SUMMARY")
print("-----------------------------------")
print("Original rows:", original_rows)
print("Cleaned rows:", len(df))
print("Missing values:", df.isnull().sum().sum())
print(
    "Duplicate holdings:",
    df.duplicated(
        subset=["amfi_code", "stock_symbol", "portfolio_date"]
    ).sum()
)
print("Unique schemes:", df["amfi_code"].nunique())
print("Unique stocks:", df["stock_symbol"].nunique())
print("Output saved:", output_file)
