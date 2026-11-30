
import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("bluestock_mf.db")

# Read SQL queries
with open("sql/queries.sql", "r", encoding="utf-8") as file:
    sql_content = file.read()

# Split individual queries
queries = [
    query.strip()
    for query in sql_content.split(";")
    if query.strip()
]

print(f"Total queries found: {len(queries)}")

# Execute each query
for i, query in enumerate(queries, start=1):
    print("\n" + "=" * 60)
    print(f"QUERY {i}")
    print("=" * 60)

    try:
        result = pd.read_sql_query(query, conn)

        print(result.to_string(index=False))
        print(f"\nRows returned: {len(result)}")

    except Exception as e:
        print("ERROR:", e)

conn.close()
