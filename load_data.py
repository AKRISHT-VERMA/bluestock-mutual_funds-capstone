
import csv
import sqlite3
from pathlib import Path
from datetime import datetime


BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data" / "processed"
DB_PATH = BASE_DIR / "bluestock_mf.db"

# CSV filename -> SQLite table name
DATASET_MAPPING = {
    "clean_nav.csv": "fact_nav",
    "clean_transactions.csv": "fact_transactions",
    "clean_performance.csv": "fact_performance",
    "clean_portfolio_holdings.csv": "fact_portfolio",
    "clean_aum_by_fund_house.csv": "fact_aum",
    "clean_monthly_sip_inflows.csv": "fact_sip_industry",
    "clean_category_inflows.csv": "fact_category_inflows",
    "clean_industry_folio_count.csv": "fact_industry_folio_count",
    "clean_benchmark_indices.csv": "fact_benchmark_indices"
}


def read_csv(filename):
    file_path = DATA_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(f"CSV not found: {file_path}")

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))

def get_table_columns(cursor, table_name):
    cursor.execute(f"PRAGMA table_info({table_name})")
    return {
        row[1]
        for row in cursor.fetchall()
    }


# --------------------------------------------------
# 4. INSERT CSV DATA INTO A TABLE
# --------------------------------------------------

def insert_csv_data(cursor, filename, table_name):

    records = read_csv(filename)

    if not records:
        print(f"{table_name}: No records found.")
        return 0

    table_columns = get_table_columns(cursor, table_name)

    # Match CSV columns with actual database columns.
    csv_columns = [
        column for column in records[0]
        if column in table_columns
    ]

    if not csv_columns:
        raise ValueError(
            f"No matching columns found for {filename} "
            f"and table {table_name}"
        )

    columns_sql = ", ".join(f'"{col}"' for col in csv_columns)
    placeholders = ", ".join("?" for _ in csv_columns)

    query = f"""
        INSERT INTO "{table_name}" ({columns_sql})
        VALUES ({placeholders})
    """

    values = []

    for record in records:
        row = []

        for column in csv_columns:
            value = record[column]

            # Convert blank CSV cells to SQL NULL.
            if value is None or value.strip() == "":
                value = None

            row.append(value)

        values.append(tuple(row))

    cursor.executemany(query, values)

    return len(values)

def populate_date_dimension(cursor):

    date_columns = [
        ("clean_nav.csv", "date"),
        ("clean_transactions.csv", "transaction_date"),
        ("clean_portfolio_holdings.csv", "portfolio_date"),
        ("clean_aum_by_fund_house.csv", "date"),
        ("clean_monthly_sip_inflows.csv", "month"),
        ("clean_category_inflows.csv", "month"),
        ("clean_industry_folio_count.csv", "month"),
        ("clean_benchmark_indices.csv", "date"),
        ("clean_fund_master.csv", "launch_date")
    ]

    all_dates = set()

    for filename, column in date_columns:
        for record in read_csv(filename):
            value = record.get(column)

            if value and value.strip():
                all_dates.add(value.strip())

    date_records = []

    for date_string in sorted(all_dates):
        date_obj = datetime.strptime(date_string, "%Y-%m-%d")

        date_records.append((
            date_string,
            date_obj.year,
            date_obj.month,
            (date_obj.month - 1) // 3 + 1,
            int(date_obj.weekday() < 5)
        ))

    cursor.executemany("""
        INSERT OR IGNORE INTO dim_date
        (date, year, month, quarter, is_weekday)
        VALUES (?, ?, ?, ?, ?)
    """, date_records)

    return len(date_records)

def main():

    if not DATA_DIR.exists():
        raise FileNotFoundError(
            f"Processed data folder not found: {DATA_DIR}"
        )

    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")

    try:
        cursor = conn.cursor()

        # Confirm all required tables exist.
        required_tables = [
            "dim_date",
            "dim_fund",
            *DATASET_MAPPING.values()
        ]

        existing_tables = {
            row[0] for row in cursor.execute("""
                SELECT name
                FROM sqlite_master
                WHERE type = 'table'
            """).fetchall()
        }

        missing_tables = set(required_tables) - existing_tables

        if missing_tables:
            raise RuntimeError(
                f"Missing database tables: {missing_tables}"
            )

        # Prevent accidental duplicate fact loading.
        for table in DATASET_MAPPING.values():
            count = cursor.execute(
                f'SELECT COUNT(*) FROM "{table}"'
            ).fetchone()[0]

            if count > 0:
                raise RuntimeError(
                    f"{table} already contains {count} records. "
                    "Loading stopped to prevent duplicates."
                )

        # Step 1: Populate date dimension.
        date_count = populate_date_dimension(cursor)

        print(f"dim_date: {date_count} dates prepared")

        # Step 2: Populate fund dimension.
        fund_count = insert_csv_data(
            cursor,
            "clean_fund_master.csv",
            "dim_fund"
        )

        print(f"dim_fund: {fund_count} funds loaded")

        # Step 3: Load all fact datasets.
        print("\nLoading fact tables...\n")

        for filename, table_name in DATASET_MAPPING.items():

            count = insert_csv_data(
                cursor,
                filename,
                table_name
            )

            print(f"{table_name}: {count} records loaded")

        # Step 4: Verify foreign keys.
        violations = cursor.execute(
            "PRAGMA foreign_key_check"
        ).fetchall()

        if violations:
            raise RuntimeError(
                f"Foreign key violations found: {violations[:10]}"
            )

        # Step 5: Commit all changes.
        conn.commit()

        print("\nDatabase loading completed successfully!")
        print("Foreign key check: PASSED")

        # Step 6: Final row count report.
        print("\nFINAL DATABASE ROW COUNTS")
        print("-" * 40)

        for table in required_tables:
            count = cursor.execute(
                f'SELECT COUNT(*) FROM "{table}"'
            ).fetchone()[0]

            print(f"{table:<30} {count:>8}")

    except Exception:
        conn.rollback()
        print("\nLoading failed. Changes have been rolled back.")
        raise

    finally:
        conn.close()


if __name__ == "__main__":
    main()
