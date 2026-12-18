import pandas as pd
import matplotlib.pyplot as plt

#read sales dataset
df=pd.read_csv("sales.csv")
# print(df.head())

#create revenue column
df["Revenue"]=df["Quantity"]*df["Price"]
print(df)