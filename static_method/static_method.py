class celsius:
    
    @staticmethod  #use static method to perform calculation
    def celsius_to_fahrenheit(c):  #satic method cannot take argument as self or cls
        return (c*9/5)+32
    
print("celsius to fahrenhit conversion:",celsius.celsius_to_fahrenheit(30))
#call static method using class name