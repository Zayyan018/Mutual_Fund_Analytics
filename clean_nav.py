
import pandas as pd
from pathlib import Path

# 1. Define file paths
input_file = Path("data/raw/nav_history (1).csv")
output_file = Path("data/processed/nav_history_cleaned.csv")

# 2. Load raw data
df = pd.read_csv(input_file)

print("Original rows:", len(df))

# 3. Convert date column to datetime
df["date"] = pd.to_datetime(
    df["date"],
    format="%d-%m-%Y",
    errors="coerce"
)

# 4. Convert NAV to numeric
df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

# 5. Convert AMFI code to numeric
df["amfi_code"] = pd.to_numeric(
    df["amfi_code"],
    errors="coerce"
)

# 6. Remove records with invalid essential values
df = df.dropna(subset=["amfi_code", "date", "nav"])

# 7. Sort by AMFI code and date
df = df.sort_values(
    by=["amfi_code", "date"]
).reset_index(drop=True)

# 8. Remove duplicate scheme-date records
df = df.drop_duplicates(
    subset=["amfi_code", "date"],
    keep="last"
)

# 9. Validate NAV greater than zero
df = df[df["nav"] > 0]

# 10. Save cleaned data
output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

# 11. Final report
print("\nNAV CLEANING SUMMARY")
print("--------------------")
print("Cleaned rows:", len(df))
print("Invalid NAV values remaining:", (df["nav"] <= 0).sum())
print("Missing values:")
print(df.isnull().sum())
print("Duplicate scheme-date records:", 
      df.duplicated(subset=["amfi_code", "date"]).sum())
print("Date data type:", df["date"].dtype)
print("Output saved to:", output_file)

