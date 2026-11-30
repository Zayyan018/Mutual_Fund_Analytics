
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, event

# --------------------------------------------------
# 1. DATABASE CONNECTION
# --------------------------------------------------

DB_PATH = "bluestock_mf.db"
DATA_DIR = Path("data/processed")

engine = create_engine(f"sqlite:///{DB_PATH}")

@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

print("Connected to SQLite database.")

# --------------------------------------------------
# 2. READ CLEANED DATASETS
# --------------------------------------------------

fund = pd.read_csv(DATA_DIR / "fund_master_cleaned.csv")
nav = pd.read_csv(DATA_DIR / "nav_history_cleaned.csv")
transactions = pd.read_csv(DATA_DIR / "investor_transactions_cleaned.csv")
performance = pd.read_csv(DATA_DIR / "scheme_performance_cleaned.csv")
aum = pd.read_csv(DATA_DIR / "aum_by_fund_house_cleaned.csv")

# Parse dates
nav["date"] = pd.to_datetime(nav["date"])
transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"]
)
aum["date"] = pd.to_datetime(aum["date"])

# --------------------------------------------------
# 3. LOAD FUND DIMENSION
# --------------------------------------------------

fund.to_sql(
    "dim_fund",
    engine,
    if_exists="append",
    index=False
)

print("dim_fund loaded:", len(fund))

# --------------------------------------------------
# 4. CREATE AND LOAD DATE DIMENSION
# --------------------------------------------------

all_dates = pd.concat([
    nav["date"],
    transactions["transaction_date"],
    aum["date"]
]).dropna().drop_duplicates()

dim_date = pd.DataFrame({"full_date": all_dates})

dim_date["date_id"] = (
    dim_date["full_date"].dt.strftime("%Y%m%d").astype(int)
)
dim_date["year"] = dim_date["full_date"].dt.year
dim_date["quarter"] = dim_date["full_date"].dt.quarter
dim_date["month"] = dim_date["full_date"].dt.month
dim_date["month_name"] = dim_date["full_date"].dt.month_name()
dim_date["day"] = dim_date["full_date"].dt.day
dim_date["day_of_week"] = dim_date["full_date"].dt.day_name()

dim_date = dim_date[
    [
        "date_id", "full_date", "year", "quarter",
        "month", "month_name", "day", "day_of_week"
    ]
]

dim_date["full_date"] = dim_date["full_date"].dt.strftime("%Y-%m-%d")

dim_date.to_sql(
    "dim_date",
    engine,
    if_exists="append",
    index=False
)

print("dim_date loaded:", len(dim_date))

# Date lookup
date_lookup = dict(
    zip(
        pd.to_datetime(dim_date["full_date"]).dt.strftime("%Y-%m-%d"),
        dim_date["date_id"]
    )
)

# --------------------------------------------------
# 5. LOAD NAV FACT
# --------------------------------------------------

nav["date_id"] = nav["date"].dt.strftime("%Y-%m-%d").map(date_lookup)

fact_nav = nav[["amfi_code", "date_id", "nav"]].copy()
fact_nav["date_id"] = fact_nav["date_id"].astype(int)

fact_nav.to_sql(
    "fact_nav",
    engine,
    if_exists="append",
    index=False
)

print("fact_nav loaded:", len(fact_nav))

# --------------------------------------------------
# 6. LOAD TRANSACTION FACT
# --------------------------------------------------

transactions["date_id"] = (
    transactions["transaction_date"]
    .dt.strftime("%Y-%m-%d")
    .map(date_lookup)
)

fact_transactions = transactions.drop(
    columns=["transaction_date"]
).copy()

fact_transactions["date_id"] = fact_transactions["date_id"].astype(int)

fact_transactions.to_sql(
    "fact_transactions",
    engine,
    if_exists="append",
    index=False
)

print("fact_transactions loaded:", len(fact_transactions))

# --------------------------------------------------
# 7. LOAD PERFORMANCE FACT
# --------------------------------------------------

performance_columns = [
    "amfi_code",
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct",
    "morningstar_rating",
    "risk_grade"
]

fact_performance = performance[performance_columns].copy()

fact_performance.to_sql(
    "fact_performance",
    engine,
    if_exists="append",
    index=False
)

print("fact_performance loaded:", len(fact_performance))

# --------------------------------------------------
# 8. LOAD AUM FACT
# --------------------------------------------------

aum["date_id"] = aum["date"].dt.strftime("%Y-%m-%d").map(date_lookup)

fact_aum = aum[
    [
        "date_id",
        "fund_house",
        "aum_lakh_crore",
        "aum_crore",
        "num_schemes"
    ]
].copy()

fact_aum["date_id"] = fact_aum["date_id"].astype(int)

fact_aum.to_sql(
    "fact_aum",
    engine,
    if_exists="append",
    index=False
)

print("fact_aum loaded:", len(fact_aum))

# --------------------------------------------------
# 9. LOAD ALL 10 CLEANED DATASETS AS SOURCE TABLES
# --------------------------------------------------

source_tables = {
    "source_fund_master": "fund_master_cleaned.csv",
    "source_nav_history": "nav_history_cleaned.csv",
    "source_transactions": "investor_transactions_cleaned.csv",
    "source_scheme_performance": "scheme_performance_cleaned.csv",
    "source_aum": "aum_by_fund_house_cleaned.csv",
    "source_benchmark_indices": "benchmark_indices_cleaned.csv",
    "source_category_inflows": "category_inflows_cleaned.csv",
    "source_industry_folios": "industry_folio_count_cleaned.csv",
    "source_monthly_sip": "monthly_sip_inflows_cleaned.csv",
    "source_portfolio_holdings": "portfolio_holdings_cleaned.csv"
}

for table_name, filename in source_tables.items():
    df = pd.read_csv(DATA_DIR / filename)

    df.to_sql(
        table_name,
        engine,
        if_exists="append",
        index=False
    )

    print(f"{table_name} loaded: {len(df)} rows")

print("\nDATABASE LOADING COMPLETED.")
engine.dispose()
