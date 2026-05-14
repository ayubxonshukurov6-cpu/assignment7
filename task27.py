import pandas as pd
import numpy as np


df = pd.read_csv("retail_supermarket_orders.csv")
def level(x):
    if x < 100:
        return "low"
    elif x < 300:
        return "medium"
    else:
        return "high"

df["purchase_level"] = df["total_amount"].apply(level)
print(df["purchase_level"])