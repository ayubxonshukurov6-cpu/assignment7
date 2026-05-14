import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("retail_supermarket_orders.csv")
print("27. Avg quantity:", df["quantity"].mean())