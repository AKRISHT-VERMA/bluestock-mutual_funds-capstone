
import requests
import pandas as pd
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent
raw_dir = project_dir / "data" / "raw"
raw_dir.mkdir(parents=True, exist_ok=True)

schemes = {
    125497: "HDFC_Top_100",
    119551: "SBI_Bluechip",
    120503: "ICICI_Bluechip",
    118632: "Nippon_Large_Cap",
    119092: "Axis_Bluechip",
    120841: "Kotak_Bluechip"
}

for amfi_code, scheme_name in schemes.items():

    url = f"https://api.mfapi.in/mf/{amfi_code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()

        if not data.get("data"):
            print(f"No NAV data found for {scheme_name}")
            continue

        nav_df = pd.DataFrame(data["data"])

        nav_df["amfi_code"] = amfi_code
        nav_df["scheme_name"] = scheme_name

        nav_df["date"] = pd.to_datetime(
            nav_df["date"],
            format="%d-%m-%Y",
            errors="coerce"
        )

        nav_df["nav"] = pd.to_numeric(
            nav_df["nav"],
            errors="coerce"
        )

        nav_df = nav_df.dropna(subset=["date", "nav"])

        nav_df = nav_df[
            ["amfi_code", "scheme_name", "date", "nav"]
        ]

        file_path = raw_dir / f"{scheme_name}_nav.csv"

        nav_df.to_csv(file_path, index=False)

        print(f"{scheme_name}: {len(nav_df)} records saved")

    except requests.exceptions.RequestException as error:
        print(f"Error fetching {scheme_name}: {error}")

    except (ValueError, KeyError) as error:
        print(f"Error processing {scheme_name}: {error}")

print("NAV extraction process completed.")
