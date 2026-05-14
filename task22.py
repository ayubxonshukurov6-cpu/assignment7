import pandas as pd


df = pd.read_csv("retail_supermarket_orders.csv")
print(df[(df["customer_age"] < 10) | (df["customer_age"] > 100)])