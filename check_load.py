
import sqlite3
import pandas as pd
from pathlib import Path

db = sqlite3.connect("bluestock_mf.db")
data_dir = Path("data/processed")

# Check star-schema tables
tables = [
    "dim_fund",
    "dim_date",
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum"
]

print("DATABASE TABLE STATUS")
for table in tables:
    count = db.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    print(f"{table}: {count} rows")

# Check required CSV columns
files = [
    "fund_master_cleaned.csv",
    "nav_history_cleaned.csv",
    "investor_transactions_cleaned.csv",
    "scheme_performance_cleaned.csv",
    "aum_by_fund_house_cleaned.csv"
]

print("\nCSV COLUMN CHECK")
for filename in files:
    df = pd.read_csv(data_dir / filename, nrows=0)
    print(f"\n{filename}")
    print(list(df.columns))

db.close()
