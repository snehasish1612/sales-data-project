import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("../data/sales_data.csv")

# Clean data
df.dropna(inplace=True)

# Create revenue column
df["Revenue"] = df["Price"] * df["Quantity"]

# Top products
top_products = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False)
print("Top Products:\n", top_products.head())

# City-wise sales
city_sales = df.groupby("City")["Revenue"].sum()
print("\nCity Sales:\n", city_sales)

# Monthly trend
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month

monthly_sales = df.groupby("Month")["Revenue"].sum()

# Plot
monthly_sales.plot(kind='line', title="Monthly Sales Trend")
plt.show()