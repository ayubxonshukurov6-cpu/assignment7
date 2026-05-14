import pandas as pd

df = pd.read_csv("retail_supermarket_orders.csv")
print(df.describe(include='all'))