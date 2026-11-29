
import requests
import pandas as pd
from pathlib import Path

# Mutual fund scheme codes
schemes = {
    "HDFC_Top_100_Direct": 119018,
    "SBI_Bluechip_Regular": 103504,
    "ICICI_Bluechip_Regular": 108466,
    "Nippon_Large_Cap_Regular": 106235,
    "Axis_Large_Cap_Regular": 112277,
    "Kotak_Large_Cap_Regular": 114458
}

output_folder = Path("data/raw")
output_folder.mkdir(parents=True, exist_ok=True)

for scheme_name, scheme_code in schemes.items():

    print(f"\nFetching {scheme_name}...")

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()

        nav_data = pd.DataFrame(data["data"])
        nav_data["scheme_code"] = scheme_code
        nav_data["scheme_name"] = data["meta"]["scheme_name"]

        output_path = output_folder / f"{scheme_name}_NAV.csv"

        nav_data.to_csv(output_path, index=False)

        print("Scheme:", data["meta"]["scheme_name"])
        print("Records:", len(nav_data))
        print("Saved:", output_path)

    except Exception as e:
        print(f"Error fetching {scheme_name}: {e}")

print("\nNAV FETCHING PROCESS COMPLETED!")
