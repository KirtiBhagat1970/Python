# Create a BankAccount class.
# Requirements:
# Store balance in __balance.
# Create a getter called balance.
# Create a setter for balance.
# Balance cannot be negative.
# Test:
# Create an account with ₹5,000.
# Print balance.
# Update balance to ₹8,000.
# Try to set balance to -1000.
# Print the final balance.
# Expected output:
# Balance: 5000
# Updated Balance: 8000
# Invalid balance!
# Final Balance: 8000
class BankAccount:
    def __init__(self,balance):
        self.__balance=balance
        
    @property
    def balance(self):
        return self.__balance
    
    @balance.setter
    def balance(self,new_balance):
        if new_balance < 0:
            print("Invalid balance!")
        else:
            self.__balance=new_balance
        
account=BankAccount(5000)

print("Balance:",account.balance)

account.balance=8000
print("updated balance:",account.balance)

account.balance=-1000

print("Final balance:",account.balance)