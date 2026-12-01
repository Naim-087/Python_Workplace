import asyncio,time

async def fetch_data(source, seconds):
    print(f"Fetching data from {source}...")

    await asyncio.sleep(seconds)

    data = f"Data from {source}"

    print(f"{source} completed!")

    return data


async def process_data(data):
    print("Processing collected data...")

    await asyncio.sleep(1)

    result = [item.upper() for item in data]

    return result


async def main():

    start_time = time.perf_counter()

    # Step 1: Fetch data concurrently
    results = await asyncio.gather(
        fetch_data("API 1", 2),
        fetch_data("API 2", 3),
        fetch_data("API 3", 1)
    )

    # Step 2: Process collected results
    processed_data = await process_data(results)

    # Step 3: Display final result
    print("Final Results:", processed_data)

    end_time = time.perf_counter()
    print(f"\nTotal Execution Time: {end_time - start_time:.2f} seconds")


asyncio.run(main())