# Create an asynchronous function square(n)
# that waits for 2 seconds and returns the square of a number.

# Use asyncio.gather() to calculate the squares of 2, 3, and 4 concurrently.
# Print all the results in a list.

import asyncio

async def square(n):
    
    await asyncio.sleep(2)
    return n*n

async def main():
    result=await asyncio.gather(
        square(2),
        square(4),
        square(5)     
    )
    print(result)
    
asyncio.run(main())
