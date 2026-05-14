import pandas as pd
import numpy as np


df = pd.read_csv("retail_supermarket_orders.csv")
print("Min:", df["total_amount"].min())