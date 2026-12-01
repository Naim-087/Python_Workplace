import asyncio
import time
async def task_one():
   print("Task 1 started.....")
   await asyncio.sleep(4)
   print("Task 1 completed")



async def task_two():
   print("Task 2 started.....")
   await asyncio.sleep(2)
   print("Task 2 completed")


async def main():
    start_time = time.perf_counter()

    await asyncio.gather(
        task_one(),
        task_two()
    )

    end_time = time.perf_counter()

    print(f"\nTotal Execution Time: {end_time - start_time:.2f} seconds")


asyncio.run(main())