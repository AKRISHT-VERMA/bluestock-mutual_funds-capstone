import sqlite3
from pathlib import Path

db_path = Path("bluestock_mf.db")
sql_path = Path("sql/queries.sql")

conn = sqlite3.connect(db_path)
conn.row_factory = sqlite3.Row

sql = sql_path.read_text(encoding="utf-8")

try:
    cursor = conn.cursor()
    statement = ""

    for line in sql.splitlines():
        statement += line + "\n"

        if sqlite3.complete_statement(statement):
            if statement.strip():
                cursor.execute(statement)

                if cursor.description:
                    rows = cursor.fetchall()
                    print("\nQuery result:")
                    print(" | ".join(cursor.description[i][0]
                                      for i in range(len(cursor.description))))

                    for row in rows:
                        print(" | ".join(str(value) for value in row))

            statement = ""

    print("\nAll queries executed successfully.")

except sqlite3.Error as error:
    print("SQL error:", error)

finally:
    conn.close()