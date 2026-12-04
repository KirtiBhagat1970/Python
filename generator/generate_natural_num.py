# Write a generator function that yields the numbers from 1 to 10. 
# Print the values using a for loop.

def numbers():
    for i in range(1,11):
        yield i

for i in numbers():
    print(i)