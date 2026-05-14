import pandas as pd
import numpy as np

df = pd.read_csv("retail_supermarket_orders.csv")
unit_price = df["unit_price"].to_numpy()
quantity = df["quantity"].to_numpy()
total_amount = df["total_amount"].to_numpy()

print(np.mean(unit_price))
print(np.mean(quantity))
print(np.mean(total_amount))
