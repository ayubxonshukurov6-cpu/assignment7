import pandas as pd


df = pd.read_csv("retail_supermarket_orders.csv")
df["total_amount"] = df["unit_price"] * df["quantity"] * (1 - df["discount_percent"] / 100) 
print(df["total_amount"])