# Q1. Movie Ticket Booking System (Easy – 5 Marks)
# Create a Python program for a movie ticket booking system.
# 1.Accept the following details from the user:
# oCustomer Name
# oNumber of Tickets
# Ticket Price
# 2.Calculate and display the total ticket cost.
# 3.Handle the following errors using exception handling:
# Customer name should not be empty.
# Number of tickets should be greater than 0.
# Ticket price should be greater than 0.
#Invalid input type.


try:
    cust_name=input("Enter customer name:")   # get customer name as input from user
    
    if cust_name=="": #if customer name is empty raise exception
        raise ValueError("Customer name should not be empty.")

    no_of_ticket=int(input("enter no of ticket:"))  # get no of ticket as input from user

    if no_of_ticket < 0:
        raise ValueError("Number of tickets should be greater than 0")

    ticket_price=int(input("Enter ticket price:"))   # get ticket price as input from user
    
    if ticket_price  <0 :
        raise ValueError("Ticket price should be greater than 0")

    total_ticket_price=no_of_ticket* ticket_price
    
    # print("custome name:",cust_name)
    # print("number of ticket:",no_of_ticket)
    # print("ticket price:",ticket_price)
    # print("total ticket price:",total_ticket_price)
   
except ValueError as e:
    print("Error:",e)

except Exception:
    print("Invalid input")

else:
    print("\ncustomer name:",cust_name)
    print("number of ticket:",no_of_ticket)
    print("ticket price:",ticket_price)
    print("total ticket price:",total_ticket_price)
   