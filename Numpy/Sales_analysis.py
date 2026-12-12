import numpy as np
#rows represents the products and column represents a days
sales=np.array([[100,120,150,130,160],
                [80,95,84,57,69],
                [200,250,156,270,203]])

products=np.array(["Laptop","Headphone","Mobile"])

#total sales per product 
total_sales=sales.sum(axis=1)
print(total_sales)

#total sales per product per day
dtotal_sales=sales.sum(axis=0)
print(dtotal_sales)

#average sales per day
avg_sales=sales.mean(axis=0)
print(avg_sales)

#best selling product
print("Best selling product:",products[np.argmax(total_sales)])