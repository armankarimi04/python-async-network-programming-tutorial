import asyncio
import time

async def my_counter():
    print(f"Started at {time.strftime('%X')}")
    await asyncio.sleep(delay=1)
    print(f"Finished at {time.strftime('%X')}")
    
    
async def main():
    await asyncio.gather(
        my_counter(),
        my_counter(),
        my_counter()
    )
    
if __name__ == "__main__":
    asyncio.run(main=main())
    
    
# multiple coroutines will run concurrently.
# asyncio.sleep function is a cooperative task yields control back to the event loop...
# allowing other coroutines to execute while it's waiting.