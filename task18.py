import pandas as pd


df = pd.read_csv("retail_supermarket_orders.csv")
df["gender"] = df["gender"].fillna("unknown")
print(df["gender"] )