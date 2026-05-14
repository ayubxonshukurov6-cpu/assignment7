import pandas as pd
import numpy as np


df = pd.read_csv("retail_supermarket_orders.csv")
unit_price = df["unit_price"].to_numpy()
print(unit_price)