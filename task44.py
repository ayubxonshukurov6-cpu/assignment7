import pandas as pd
import numpy as np


df = pd.read_csv("retail_supermarket_orders.csv")
print(df.sort_values("total_amount", ascending=False).head(10))