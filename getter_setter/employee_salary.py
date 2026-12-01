# Create an Employee class.
# Store salary in __salary.
# Create a getter property called salary.
# Create a setter for salary.
# Salary must be greater than zero.
# Test:
# Initial salary: 25000
# Update salary to 30000
# Try to update salary to 0
# Display final salary

class Employee:
    def __init__(self,salary):
        self.__salary=salary
    
    @property
    def salary(self):
        return self.__salary
    
    @salary.setter
    def salary(self,new_salary):
        if new_salary > 0:
            self.__salary=new_salary
        else:
            print("Invalid salary")
           

e=Employee(25000)

print("Initial salary:",e.salary)

e.salary=30000

print("Updated salary:",e.salary)

e.salary=0

print("Updated salary:",e.salary)

print("Final salary:",e.salary)    
