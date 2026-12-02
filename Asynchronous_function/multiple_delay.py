# Multiple Delayed Tasks
# Create three asynchronous functions:
# Task 1 waits for 3 seconds and returns "Task 1 Done".
# Task 2 waits for 1 second and returns "Task 2 Done".
# Task 3 waits for 2 seconds and returns "Task 3 Done".
# Execute all three using asyncio.gather() and print the returned list.

import asyncio

async def Task1():
    print("Task 1 start")
    await asyncio.sleep(3)
    print("Task 1 done")

async def Task2():
    print("Task 2 start")
    await asyncio.sleep(1)
    print("Task 2 done")

async def Task3():
    print("Task 3 start")
    await asyncio.sleep(2)
    print("Task 3 done")
    
async def main():
    result= await asyncio.gather(
        Task1(),
        Task2(),
        Task3()
    )

asyncio.run(main())