# Q3. Online Shopping Order Management System (Difficult – 8 Marks)
# Create a Python program for an online shopping order system.
# 1.Create a class named Order with:
# Order ID
# Product Name
# Quantity
# Available Stock
# 2.Create the following methods:
# place_order()
# update_stock()
# display_order()
# 3.Handle the following exceptions:
# Invalid Order ID
# Quantity less than or equal to zero
# Ordered quantity greater than available stock
# 4.Create two threads:
# Order Processing Thread
# Stock Update Thread
# 5.Display the updated stock after order processing.


import threading  # import thread module

class Order:
    #create a constructor
    def __init__(self, order_id, name, quantity, available_stock):
        self.order_id = order_id
        self.name = name
        self.quantity = quantity
        self.available_stock = available_stock

    # Place Order
    def place_order(self):
        print("\nOrder Processing Started...")
        print("Order ID:", self.order_id)
        print("Product Name:", self.name)
        print("Quantity:", self.quantity)

    # Update Stock
    def update_stock(self):
        self.available_stock = self.available_stock - self.quantity
        print("\nStock Updated Successfully!")

    # Display Order
    def display_order(self):
        print("\n----- Order Details -----")
        print("Order ID:", self.order_id)
        print("Product Name:", self.name)
        print("Ordered Quantity:", self.quantity)
        print("Available Stock:", self.available_stock)


try:
    order_id = input("Enter Order ID: ")

    if not order_id.isdigit():
        raise ValueError("Invalid Order ID")

    name = input("Enter Product Name: ")

    quantity = int(input("Enter Quantity: "))

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    available_stock = int(input("Enter Available Stock: "))

    if available_stock < 0:
        raise ValueError("Available stock cannot be negative")

    if quantity > available_stock:
        raise ValueError("Ordered quantity greater than available stock")

    # Create Order Object
    o = Order(order_id, name, quantity, available_stock)

    # Create two threads
    Order_Processing = threading.Thread(target=o.place_order)

    Stock_Update = threading.Thread(target=o.update_stock)

    # Start threads
    Order_Processing.start()
    Order_Processing.join()

    Stock_Update.start()
    Stock_Update.join()

    # Display updated order
    o.display_order()

except ValueError as e:
    print("Error:", e)

