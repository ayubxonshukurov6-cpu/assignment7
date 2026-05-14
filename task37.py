import pandas as pd
import numpy as np


df = pd.read_csv("retail_supermarket_orders.csv")
print(df["payment_method"].value_counts())