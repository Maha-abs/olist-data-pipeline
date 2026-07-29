import sqlite3
import pandas as pd

# Path to the SQLite database file
DB_PATH = "olist.sqlite"

# Connect to the database
conn = sqlite3.connect(DB_PATH)

# Get list of all tables
tables = pd.read_sql("SELECT name FROM sqlite_master WHERE type='table';", conn)
print("Tables in database:")
print(tables)

# Show first 5 rows from the orders table
print("\nSample from orders table:")
orders_sample = pd.read_sql("SELECT * FROM orders LIMIT 5;", conn)
print(orders_sample)

# Show row count for each table
print("\nRow count per table:")
for table_name in tables["name"]:
    count = pd.read_sql(f"SELECT COUNT(*) as count FROM {table_name};", conn)
    print(f"{table_name}: {count['count'][0]} rows")

conn.close()
