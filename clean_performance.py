
import pandas as pd

file_path = "data/raw/01_fund_master.xlsx"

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

print("\nDuplicate AMFI codes:", df["amfi_code"].duplicated().sum())
