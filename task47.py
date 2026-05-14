import pandas as pd
import numpy as np


df = pd.read_csv("retail_supermarket_orders.csv")
total_amount = df["total_amount"].to_numpy()
print(total_amount)