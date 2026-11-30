
import pandas as pd
from pathlib import Path

input_file = Path("data/raw/_benchmark_indices (2).csv.xlsx")
output_file = Path("data/processed/benchmark_indices_cleaned.csv")

df = pd.read_excel(input_file)

original_rows = len(df)

df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["index_name"] = df["index_name"].astype("string").str.strip()
df["close_value"] = pd.to_numeric(df["close_value"], errors="coerce")

# Remove invalid records
df = df.dropna(subset=["date", "index_name", "close_value"])
df = df[df["close_value"] > 0]

# Remove duplicate index/date observations
df = df.drop_duplicates(
    subset=["date", "index_name"], keep="last"
)

df = df.sort_values(
    ["index_name", "date"]
).reset_index(drop=True)

output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("BENCHMARK CLEANING SUMMARY")
print("--------------------------")
print("Original rows:", original_rows)
print("Cleaned rows:", len(df))
print("Missing values:", df.isnull().sum().sum())
print("Duplicate index/date records:",
      df.duplicated(subset=["date", "index_name"]).sum())
print("Unique indices:", df["index_name"].nunique())
print("Output saved:", output_file)
