
import pandas as pd
from pathlib import Path

input_file = Path("data/raw/_industry_folio_count.csv.xlsx")
output_file = Path("data/processed/industry_folio_count_cleaned.csv")

df = pd.read_excel(input_file)
original_rows = len(df)

df["month"] = pd.to_datetime(
    df["month"], format="%Y-%m", errors="coerce"
)

folio_columns = [
    "total_folios_crore",
    "equity_folios_crore",
    "debt_folios_crore",
    "hybrid_folios_crore",
    "others_folios_crore"
]

for column in folio_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

df = df.dropna(subset=["month"] + folio_columns)
df = df.drop_duplicates(subset=["month"], keep="last")
df = df.sort_values("month").reset_index(drop=True)

output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("INDUSTRY FOLIO CLEANING SUMMARY")
print("--------------------------------")
print("Original rows:", original_rows)
print("Cleaned rows:", len(df))
print("Missing values:", df.isnull().sum().sum())
print("Duplicate months:", df.duplicated(subset=["month"]).sum())
print("Date range:", df["month"].min(), "to", df["month"].max())
print("Output saved:", output_file)
