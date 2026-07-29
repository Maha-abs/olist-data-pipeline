import sqlite3
import pandas as pd
import os

DB_PATH = "olist.sqlite"
conn = sqlite3.connect(DB_PATH)

# Join orders with payments to calculate monthly revenue
query = """
SELECT
    strftime('%Y-%m', o.order_purchase_timestamp) AS month,
    SUM(p.payment_value) AS total_revenue,
    COUNT(DISTINCT o.order_id) AS total_orders
FROM orders o
JOIN order_payments p ON o.order_id = p.order_id
WHERE o.order_status = 'delivered'
GROUP BY month
ORDER BY month;
"""

monthly_revenue = pd.read_sql(query, conn)
print("Monthly Revenue:")
print(monthly_revenue)

# Save the result to a CSV file so we can use it later for the dashboard
output_path = os.path.join(os.getcwd(), "monthly_revenue.csv")
monthly_revenue.to_csv(output_path, index=False)
print(f"\nSaved to: {output_path}")
print(f"File exists check: {os.path.exists(output_path)}")

conn.close()