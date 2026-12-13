import pandas as pd

marks=pd.Series([78,89,63,56])
print(marks)

#creating series with custom index
marks=pd.Series([78,89,63,56],
                index=["Rohit","Aarya","Swara","Ketan"])

print(marks)
print(marks["Ketan"] and ["Rohit"]  )

print(marks.mean())
print(marks.min())
print(marks.max())
print(marks.sum())