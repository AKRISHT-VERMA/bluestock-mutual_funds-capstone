import sqlite3
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
SCHEMA_PATH = BASE_DIR / "sql" / "schema.sql"
DB_PATH = BASE_DIR / "bluestock_mf.db"

# Connect to SQLite database
conn = sqlite3.connect(DB_PATH)

try:
    conn.execute("PRAGMA foreign_keys = ON")

    # Read and execute schema
    with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
        schema = file.read()

    conn.executescript(schema)

    print("Database created successfully!")

    # Verify tables
    cursor = conn.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        ORDER BY name;
    """)

    print("\nTables created:")
    for table in cursor.fetchall():
        print(table[0])

finally:
    conn.close()