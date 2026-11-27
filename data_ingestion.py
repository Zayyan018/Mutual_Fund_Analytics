
from pathlib import Path
import pandas as pd

# Project data folder
DATA_DIR = Path("data/raw")

# Store all loaded datasets
datasets = {}

print("=" * 70)
print("MUTUAL FUND ANALYTICS - DATA INGESTION")
print("=" * 70)

# Read every CSV and Excel file
for file_path in DATA_DIR.iterdir():

    if not file_path.is_file():
        continue

    try:
        if file_path.suffix.lower() == ".csv":
            df = pd.read_csv(file_path)

        elif file_path.suffix.lower() in [".xlsx", ".xls"]:
            df = pd.read_excel(file_path)

        else:
            print(f"Skipping unsupported file: {file_path.name}")
            continue

        datasets[file_path.name] = df

        print("\n" + "=" * 70)
        print(f"DATASET: {file_path.name}")
        print("=" * 70)

        # Number of rows and columns
        print("\nSHAPE:")
        print(df.shape)

        # Column names and data types
        print("\nDATA TYPES:")
        print(df.dtypes)

        # First five records
        print("\nFIRST FIVE ROWS:")
        print(df.head())

        # Missing values
        print("\nMISSING VALUES:")
        print(df.isnull().sum())

    except Exception as error:
        print(f"\nERROR loading {file_path.name}: {error}")

print("\n" + "=" * 70)
print(f"TOTAL DATASETS LOADED: {len(datasets)}")
print("=" * 70)


# DATA QUALITY SUMMARY

summary = []

for filename, df in datasets.items():
    summary.append({
        "Dataset": filename,
        "Rows": df.shape[0],
        "Columns": df.shape[1],
        "Missing Cells": df.isnull().sum().sum(),
        "Duplicate Rows": df.duplicated().sum()
    })

summary_df = pd.DataFrame(summary)

print("\nDATA QUALITY SUMMARY")
print(summary_df.to_string(index=False))

# Save report
summary_df.to_csv("reports/data_quality_summary.csv", index=False)

print("\nData quality report saved successfully!")


# AMFI CODE VALIDATION

fund_master = datasets["01_fund_master.xlsx"]
nav_history = datasets["nav_history (1).csv"]

master_codes = set(fund_master["amfi_code"].dropna())
nav_codes = set(nav_history["amfi_code"].dropna())

missing_codes = master_codes - nav_codes
extra_codes = nav_codes - master_codes

print("\n" + "=" * 60)
print("AMFI CODE VALIDATION")
print("=" * 60)

print("Unique codes in Fund Master:", len(master_codes))
print("Unique codes in NAV History:", len(nav_codes))

print("Fund Master codes missing in NAV History:", len(missing_codes))
print("NAV codes not present in Fund Master:", len(extra_codes))

if missing_codes:
    print("\nMissing AMFI codes:")
    print(sorted(missing_codes))
else:
    print("\nAll Fund Master AMFI codes exist in NAV History.")

print("\nNAV date range:")
print(nav_history["date"].min(), "to", nav_history["date"].max())


# ==========================================
# FUND MASTER EXPLORATION
# ==========================================

import pandas as pd

fund_master = pd.read_excel("data/raw/01_fund_master.xlsx")

print("\n" + "=" * 50)
print("FUND MASTER EXPLORATION")
print("=" * 50)

print("\n1. UNIQUE FUND HOUSES:")
print(fund_master["fund_house"].unique())
print("Total:", fund_master["fund_house"].nunique())

print("\n2. UNIQUE CATEGORIES:")
print(fund_master["category"].unique())

print("\n3. UNIQUE SUB-CATEGORIES:")
print(fund_master["sub_category"].unique())

print("\n4. UNIQUE RISK CATEGORIES:")
print(fund_master["risk_category"].unique())

print("\n5. SCHEME PLAN DISTRIBUTION:")
print(fund_master["plan"].value_counts())

print("\n6. AMFI CODE INFORMATION:")
print("Total scheme records:", len(fund_master))
print("Unique AMFI codes:", fund_master["amfi_code"].nunique())
print("Duplicate AMFI codes:", fund_master["amfi_code"].duplicated().sum())

print("\n7. FUND HOUSE SCHEME COUNTS:")
print(fund_master["fund_house"].value_counts())

print("\nFUND MASTER EXPLORATION COMPLETED!")


# FUND MASTER EXPLORATION

import pandas as pd

fund_master = pd.read_excel("data/raw/01_fund_master.xlsx")

print("\nFUND MASTER EXPLORATION")

print("\nUnique Fund Houses:")
print(fund_master["fund_house"].unique())
print("Total:", fund_master["fund_house"].nunique())

print("\nCategories:")
print(fund_master["category"].unique())

print("\nSub-categories:")
print(fund_master["sub_category"].unique())

print("\nRisk Categories:")
print(fund_master["risk_category"].unique())

print("\nPlan Distribution:")
print(fund_master["plan"].value_counts())

print("\nAMFI Code Analysis:")
print("Total records:", len(fund_master))
print("Unique codes:", fund_master["amfi_code"].nunique())
print("Duplicate codes:", fund_master["amfi_code"].duplicated().sum())

print("\nSchemes per Fund House:")
print(fund_master["fund_house"].value_counts())


# =====================================
# FUND MASTER EXPLORATION
# =====================================

fund_master = pd.read_excel("data/raw/01_fund_master.xlsx")

print("\n========== FUND MASTER EXPLORATION ==========")

print("\nUnique Fund Houses:")
print(fund_master["fund_house"].unique())
print("Total:", fund_master["fund_house"].nunique())

print("\nCategories:")
print(fund_master["category"].unique())

print("\nSub-categories:")
print(fund_master["sub_category"].unique())

print("\nRisk Categories:")
print(fund_master["risk_category"].unique())

print("\nPlan Distribution:")
print(fund_master["plan"].value_counts())

print("\nAMFI Code Analysis:")
print("Total records:", len(fund_master))
print("Unique codes:", fund_master["amfi_code"].nunique())
print("Duplicate codes:", fund_master["amfi_code"].duplicated().sum())

print("\nSchemes per Fund House:")
print(fund_master["fund_house"].value_counts())

print("\n========== EXPLORATION COMPLETED ==========")

