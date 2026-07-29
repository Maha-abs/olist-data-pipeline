import pandas as pd
import matplotlib.pyplot as plt

# Read the CSV file we created in the previous step
df = pd.read_csv("monthly_revenue.csv")

# Create a simple line chart of monthly revenue
plt.figure(figsize=(10, 5))
plt.plot(df["month"], df["total_revenue"], marker="o")
plt.title("Monthly Revenue - Olist E-commerce")
plt.xlabel("Month")
plt.ylabel("Revenue (BRL)")
plt.xticks(rotation=45)
plt.tight_layout()

# Save the chart as an image file
plt.savefig("monthly_revenue_chart.png")
print("Chart saved as monthly_revenue_chart.png")

# Also display it
plt.show()

