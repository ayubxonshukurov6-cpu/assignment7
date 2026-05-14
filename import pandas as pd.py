import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("retail_supermarket_orders.csv")

plt.hist(df["customer_age"])

plt.title("Customer Age Histogram")

plt.show()