import pandas as pd
import numpy as np

df = pd.read_csv("retail_supermarket_orders.csv")
total_amount = df["total_amount"].to_numpy()



print("42 total_amount > 150:", np.sum(total_amount > 150))