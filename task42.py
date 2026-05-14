import pandas as pd
import numpy as np


df = pd.read_csv("retail_supermarket_orders.csv")
print(df.groupby("payment_method")["total_amount"].mean())