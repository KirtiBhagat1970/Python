# Create a generator that yields the numbers 10, 20, 30, 40, and 50 
# using separate yield statements. 
# Retrieve the values using next().

def numbers():
    yield 10
    yield 20
    yield 30
    yield 40
    yield 50

n=numbers()   
for _ in range(10):
    try:
        print(next(n))
    except StopIteration:
        break