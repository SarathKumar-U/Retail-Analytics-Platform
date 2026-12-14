
import sqlite3
from pathlib import Path

import pandas as pd


# ==========================================
# PROJECT: RETAIL ANALYTICS PLATFORM
# TASK: SQL BUSINESS ANALYSIS
# ==========================================

# STEP 1: DEFINE FILE PATHS

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "data" / "database" / "retail.db"
SQL_PATH = BASE_DIR / "sql" / "retail_analysis.sql"


# STEP 2: CHECK REQUIRED FILES

if not DB_PATH.exists():
    raise FileNotFoundError(
        f"Database not found: {DB_PATH}. "
        "Run src/load_sqlite.py first."
    )

if not SQL_PATH.exists():
    raise FileNotFoundError(
        f"SQL analysis file not found: {SQL_PATH}"
    )


# STEP 3: READ SQL FILE

sql_content = SQL_PATH.read_text(encoding="utf-8")

# Split SQL statements safely using SQLite's parser.
queries = []
statement = ""

for line in sql_content.splitlines(keepends=True):
    statement += line

    if sqlite3.complete_statement(statement):
        if statement.strip():
            queries.append(statement.strip())
        statement = ""

if statement.strip():
    raise ValueError(
        "Incomplete SQL statement detected in retail_analysis.sql"
    )

if not queries:
    raise ValueError("No SQL queries found in the SQL file.")


# STEP 4: EXECUTE SQL ANALYSIS

print("=" * 60)
print("RETAIL ANALYTICS - SQL BUSINESS ANALYSIS")
print("=" * 60)

try:
    with sqlite3.connect(DB_PATH) as connection:

        # Verify that the required table exists.
        table_check = pd.read_sql_query(
            """
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
              AND name = 'orders'
            """,
            connection
        )

        if table_check.empty:
            raise ValueError(
                "Required table 'orders' does not exist."
            )

        for number, query in enumerate(queries, start=1):

            print("\n" + "=" * 60)
            print(f"SQL ANALYSIS {number}")
            print("=" * 60)

            result = pd.read_sql_query(query, connection)

            if result.empty:
                print("No records found.")
            else:
                print(result.to_string(index=False))

    print("\n" + "=" * 60)
    print("ALL SQL ANALYSES COMPLETED SUCCESSFULLY!")
    print("=" * 60)

except (sqlite3.Error, pd.errors.DatabaseError) as error:
    raise RuntimeError(
        f"SQL analysis execution failed: {error}"
    ) from error
