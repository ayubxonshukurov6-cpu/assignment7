import pandas as pd


df = pd.read_csv("retail_supermarket_orders.csv")
df = df[(df["discount_percent"] >= 0) & (df["discount_percent"] <= 50)]
print(df)