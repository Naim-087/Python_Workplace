import asyncio , time

async def download_file(filename, seconds):
    print(f"Downloading {filename}...")
    await asyncio.sleep(seconds)
    print(f"{filename} downloaded successfully!")

async def main():
    start_time = time.perf_counter()
    await asyncio.gather(
        download_file("image.jpg", 2),
        download_file("dataset.csv", 3),
        download_file("model.pth", 1)
    )

    print("All downloads completed!")

    end_time = time.perf_counter()
    print(f"\nTotal Execution Time: {end_time - start_time:.2f} seconds")

asyncio.run(main())