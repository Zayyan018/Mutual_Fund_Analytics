import pandas as pd
from pathlib import Path

folder = Path("data/processed")

for file in sorted(folder.glob("*_cleaned.csv")):
    df = pd.read_csv(file)

    print(f"\n{'=' * 60}")
    print(f"FILE: {file.name}")
    print(f"ROWS: {len(df)}")
    print("COLUMNS AND DATA TYPES:")

    for column, dtype in df.dtypes.items():
        print(f"{column}: {dtype}")