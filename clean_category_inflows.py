
import pandas as pd
from pathlib import Path

input_file = Path("data/raw/_category_inflows.csv.xlsx")
output_file = Path("data/processed/category_inflows_cleaned.csv")

df = pd.read_excel(input_file)

original_rows = len(df)

# Convert and standardise columns
df["month"] = pd.to_datetime(
    df["month"], format="%Y-%m", errors="coerce"
)
df["category"] = df["category"].astype("string").str.strip()
df["net_inflow_crore"] = pd.to_numeric(
    df["net_inflow_crore"], errors="coerce"
)

# Remove invalid records
df = df.dropna(
    subset=["month", "category", "net_inflow_crore"]
)

# Remove duplicate month/category combinations
df = df.drop_duplicates(
    subset=["month", "category"], keep="last"
)

# Sort and save
df = df.sort_values(
    ["month", "category"]
).reset_index(drop=True)

output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("CATEGORY INFLOWS CLEANING SUMMARY")
print("---------------------------------")
print("Original rows:", original_rows)
print("Cleaned rows:", len(df))
print("Missing values:", df.isnull().sum().sum())
print(
    "Duplicate month/category records:",
    df.duplicated(subset=["month", "category"]).sum()
)
print("Unique categories:", df["category"].nunique())
print("Inflow range:", df["net_inflow_crore"].min(),
      "to", df["net_inflow_crore"].max())
print("Output saved:", output_file)


import pandas as pd

file_path = "data/raw/_industry_folio_count.csv.xlsx"

df = pd.read_excel(file_path)

print("Dataset shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nFirst 5 records:")
print(df.head().to_string())

print("\nMissing values:")
print(df.isnull().sum())
