
import sqlite3

conn = sqlite3.connect("bluestock_mf.db")
conn.execute("PRAGMA foreign_keys = ON")

tables = [
    "dim_fund",
    "dim_date",
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum",
    "source_fund_master",
    "source_nav_history",
    "source_transactions",
    "source_scheme_performance",
    "source_aum",
    "source_benchmark_indices",
    "source_category_inflows",
    "source_industry_folios",
    "source_monthly_sip",
    "source_portfolio_holdings"
]

print("DATABASE ROW COUNT VERIFICATION")
print("-" * 40)

for table in tables:
    count = conn.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    print(f"{table}: {count:,}")

print("\nFOREIGN KEY VALIDATION")
print("-" * 40)

for table in [
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum"
]:
    errors = conn.execute(
        f"PRAGMA foreign_key_check('{table}')"
    ).fetchall()

    print(f"{table}: {'PASS' if not errors else errors}")

conn.close()
