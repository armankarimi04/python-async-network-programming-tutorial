import asyncio

async def coro():
    print("Coroutine started.")
    await asyncio.sleep(delay=1)
    print("Coroutine finished.")
    
async def main():
    loop = asyncio.get_event_loop()
    loop.create_task(coro())
    await asyncio.sleep(2)
    
if __name__ == "__main__":
    asyncio.run(main())
    
# Event loop creates a taks for coro coroutine and schedules it, while coro is sleeping, event loop can process other tasks or events

# asyncio.SelectorEventLoop -> the default event loop, suitable for most applications.
# asyncio.ProactorEventLoop -> Optmized for async IO in Windows
# asyncio.UnixSelectorEventLoop -> Optimized for Unix-like systems