
import pandas as pd
from pathlib import Path

input_file = Path("data/raw/_aum_by_fund_house (2).xlsx")
output_file = Path("data/processed/aum_by_fund_house_cleaned.csv")

df = pd.read_excel(input_file)

original_rows = len(df)

# Standardise text
df["fund_house"] = df["fund_house"].astype("string").str.strip()

# Convert columns
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["aum_lakh_crore"] = pd.to_numeric(
    df["aum_lakh_crore"], errors="coerce"
)
df["aum_crore"] = pd.to_numeric(df["aum_crore"], errors="coerce")
df["num_schemes"] = pd.to_numeric(df["num_schemes"], errors="coerce")

# Remove invalid records
df = df.dropna(
    subset=["date", "fund_house", "aum_lakh_crore", "aum_crore", "num_schemes"]
)

# Validate positive values
df = df[
    (df["aum_lakh_crore"] > 0) &
    (df["aum_crore"] > 0) &
    (df["num_schemes"] > 0)
]

# Remove duplicate fund-house/date records
df = df.drop_duplicates(
    subset=["date", "fund_house"], keep="last"
)

df = df.sort_values(
    ["date", "fund_house"]
).reset_index(drop=True)

output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("AUM CLEANING SUMMARY")
print("--------------------")
print("Original rows:", original_rows)
print("Cleaned rows:", len(df))
print("Missing values:", df.isnull().sum().sum())
print("Duplicate date/fund-house records:",
      df.duplicated(subset=["date", "fund_house"]).sum())
print("Date range:", df["date"].min(), "to", df["date"].max())
print("Output saved:", output_file)
