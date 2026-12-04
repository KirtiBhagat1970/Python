# Write a generator that takes a list of numbers
# and yields only the positive numbers.

#generator
square=(number*number for number in range(1,10))
for i in square:
    print(i)

#list  
square=[number*number for number in range(1,10)]
print(square)