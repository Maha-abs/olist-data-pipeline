import sqlite3
import pandas as pd

DB_PATH = "olist.sqlite"
conn = sqlite3.connect(DB_PATH)

# ---- Top selling product categories ----
top_products_query = """
SELECT
    t.product_category_name_english AS category,
    COUNT(oi.order_item_id) AS items_sold,
    SUM(oi.price) AS total_sales
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
JOIN product_category_name_translation t
    ON p.product_category_name = t.product_category_name
GROUP BY t.product_category_name_english
ORDER BY total_sales DESC
LIMIT 10;
"""

top_products = pd.read_sql(top_products_query, conn)
print("Top 10 Product Categories by Sales:")
print(top_products)
top_products.to_csv("top_products.csv", index=False)

# ---- Customer satisfaction (review scores) ----
reviews_query = """
SELECT
    review_score,
    COUNT(*) AS review_count
FROM order_reviews
GROUP BY review_score
ORDER BY review_score;
"""

reviews = pd.read_sql(reviews_query, conn)
print("\nCustomer Review Score Distribution:")
print(reviews)
reviews.to_csv("review_scores.csv", index=False)

# Average review score overall
avg_score = pd.read_sql("SELECT AVG(review_score) as avg_score FROM order_reviews;", conn)
print(f"\nAverage Review Score: {avg_score['avg_score'][0]:.2f} / 5.0")

conn.close()
print("\nDone. Files saved: top_products.csv, review_scores.csv")