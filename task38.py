import pandas as pd
import numpy as np


df = pd.read_csv("retail_supermarket_orders.csv")
df["purchase_level"] = df["total_amount"].apply(
    lambda x: "low" if x < 100 else "medium" if x < 300 else "high"
)
print(df["purchase_level"].value_counts())
