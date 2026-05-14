import pandas as pd
import numpy as np


df = pd.read_csv("retail_supermarket_orders.csv")
df["high_value_order"] = np.where(df["total_amount"] > 150, 1, 0)
print(df["high_value_order"])