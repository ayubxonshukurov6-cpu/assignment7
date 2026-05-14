import pandas as pd


df = pd.read_csv("retail_supermarket_orders.csv")
print("Age below 10 or above 100 is unrealistic")
print("Quantity below 1 is invalid")
print("Discount below 0 or above 50 is unrealistic")