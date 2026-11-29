import pandas as pd
from pathlib import Path

master = pd.read_excel("data/raw/01_fund_master.xlsx")

master_codes = set(master["amfi_code"])

nav_files = Path("data/raw").glob("*_NAV.csv")

print("\nLIVE NAV VALIDATION")
print("=" * 60)

for file in sorted(nav_files):
    nav = pd.read_csv(file)

    code = int(nav["scheme_code"].iloc[0])
    name = nav["scheme_name"].iloc[0]

    print("\nFile:", file.name)
    print("Scheme:", name)
    print("Code:", code)

    if code in master_codes:
        print("Status: MATCHED")
    else:
        print("Status: NOT FOUND IN FUND MASTER")

print("\nVALIDATION COMPLETED")