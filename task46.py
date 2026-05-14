import pandas as pd
import numpy as np


df = pd.read_csv("retail_supermarket_orders.csv")
quantity = df["quantity"].to_numpy()
print(quantity)