# Olist E-commerce Data Pipeline & Dashboard

An end-to-end data pipeline project built with Python, SQL, and Streamlit,
using the Olist Brazilian e-commerce dataset.

## What this project does

1. **Extract**: Reads raw data from a SQLite database (99K+ orders, customers, products, reviews).
2. **Transform**: Uses SQL queries (joins, aggregations) to compute key business metrics:
   - Monthly revenue trends
   - Top-selling product categories
   - Customer satisfaction (review score distribution)
3. **Load**: Saves transformed results as CSV files.
4. **Visualize**: Presents everything in an interactive Streamlit dashboard.

## Tech stack

- Python (pandas, sqlite3)
- SQL (joins, aggregations, grouping)
- Streamlit (interactive dashboard)
- Matplotlib (static charts)

## Project structure

```
pipeline_project/
├── 01_explore.py              # Initial data exploration
├── 02_monthly_revenue.py      # Monthly revenue transformation
├── 03_plot_revenue.py         # Static chart of revenue
├── 04_products_and_reviews.py # Top products & review score analysis
├── dashboard.py                # Interactive Streamlit dashboard
├── monthly_revenue.csv         # Output: revenue by month
├── top_products.csv            # Output: top 10 product categories
├── review_scores.csv           # Output: review score distribution
└── README.md
```

## How to run

1. Download the dataset: [Olist E-commerce SQLite dataset on Kaggle](https://www.kaggle.com/datasets/terenciop/e-commerce-dataset-by-olist-as-an-sqlite-database)
2. Place `olist.sqlite` in the project folder
3. Install dependencies:
   ```
   pip install pandas matplotlib streamlit
   ```
4. Run the pipeline scripts in order:
   ```
   python 01_explore.py
   python 02_monthly_revenue.py
   python 04_products_and_reviews.py
   ```
5. Launch the dashboard:
   ```
   streamlit run dashboard.py
   ```

## Dataset

[Olist Brazilian E-commerce Dataset](https://www.kaggle.com/datasets/terenciop/e-commerce-dataset-by-olist-as-an-sqlite-database) — a real-world dataset of ~100K orders from a Brazilian online marketplace, including customer, order, payment, product, and review data.

## Key insights found

- Revenue grew substantially from late 2016 to late 2017, then stabilized through 2018.
- Health & Beauty was the top-selling product category by total sales.
- Average customer review score was 4.09/5.0, with the majority of reviews being 5-star.
