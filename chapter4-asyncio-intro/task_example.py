import asyncio

async def my_coroutine():
    print("Processing...")
    return "Hi"

task = asyncio.create_task(my_coroutine())

# NOT SURE ABOUT THIS, IT's my own design
# await task can't be outside function
async def main():
    await task

if __name__ == "__main__":
    asyncio.run(main())
