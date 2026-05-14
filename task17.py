import pandas as pd


df = pd.read_csv("retail_supermarket_orders.csv")
df["customer_age"] = df["customer_age"].fillna(df["customer_age"].mean())
print(df["customer_age"])
