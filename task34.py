import pandas as pd
import numpy as np


df = pd.read_csv("retail_supermarket_orders.csv")
print("29. Max:", df["total_amount"].max())