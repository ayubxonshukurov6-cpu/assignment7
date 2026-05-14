import pandas as pd
import numpy as np


df = pd.read_csv("retail_supermarket_orders.csv")
discount = df["discount_percent"].to_numpy()
print(discount)