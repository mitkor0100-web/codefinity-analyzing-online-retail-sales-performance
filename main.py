import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load subset for performance
df = pd.read_csv("online_retail.csv")

# Your code starts here

# Count the number of purchases for each product description
product_counts = df['Description'].value_counts()

# Display the top 10 products by purchase count
top_10_products = product_counts.head(10)
print("Top 10 most frequently purchased products:")
print(top_10_products)

# Analyze the next 10 most popular products (ranks 11–20)
next_10_products = product_counts.iloc[10:20]
print("\nNext 10 most frequently purchased products (ranks 11–20):")
print(next_10_products)