import pandas as pd


df = pd.read_csv("retail_supermarket_orders.csv")
df["discount_percent"] = df["discount_percent"].fillna(0)
print(df["discount_percent"])