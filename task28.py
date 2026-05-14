import pandas as pd
import numpy as np


df = pd.read_csv("retail_supermarket_orders.csv")
df["is_discounted"] = np.where(df["discount_percent"] > 0, 1, 0)
print(df["is_discounted"])
