
from pathlib import Path
import pandas as pd

# Set the project and raw data paths
project_root = Path(__file__).resolve().parent.parent
raw_data_dir = project_root / "data" / "raw"

# Find all CSV files in the raw data folder
csv_files = sorted(raw_data_dir.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError(f"No CSV files found in {raw_data_dir}")

datasets = {}

print(f"Found {len(csv_files)} CSV files.\n")

# Load and inspect each dataset
for file_path in csv_files:
    dataset_name = file_path.stem

    try:
        try:
            df = pd.read_csv(
                file_path,
                low_memory=False,
                encoding="utf-8-sig"
            )
        except UnicodeDecodeError:
            df = pd.read_csv(
                file_path,
                low_memory=False,
                encoding="cp1252"
            )

        datasets[dataset_name] = df

        print(f"\nDataset: {dataset_name}")
        print(f"Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")

        print("\nColumns:")
        print(df.columns.tolist())

        print("\nData types:")
        print(df.dtypes)

        # Check missing values
        missing_values = pd.DataFrame({
            "Missing Count": df.isnull().sum(),
            "Missing Percentage": (
                df.isnull().mean() * 100
            ).round(2)
        })

        missing_values = missing_values[
            missing_values["Missing Count"] > 0
        ]

        print("\nMissing values:")
        if missing_values.empty:
            print("No missing values found.")
        else:
            print(missing_values)

        # Check duplicate records
        print(f"\nDuplicate rows: {df.duplicated().sum()}")

        print("\nFirst five records:")
        print(df.head())

        print("Dataset loaded successfully.")

    except Exception as error:
        print(f"\nError loading {file_path.name}: {error}")


# Summarize successfully loaded datasets
print("\nDataset ingestion summary:")

for name, df in datasets.items():
    print(f"{name}: {df.shape[0]:,} rows × {df.shape[1]} columns")

print(f"\nSuccessfully loaded {len(datasets)} out of {len(csv_files)} datasets.")
