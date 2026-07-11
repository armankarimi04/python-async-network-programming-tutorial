import asyncio


async def my_coroutine():
    print("Coroutine started")
    await asyncio.sleep(1)
    print("Coroutine finished")
    
    
# When an async function is called, it isn't executed immediately.
# instead it returns a coroutine object.

# The await keyword is used within another coroutine to pause execution until the awaited coroutine completes.

async def main():
    await my_coroutine()
    print("Main function finished.")
    

if __name__ == "__main__":
    asyncio.run(main())