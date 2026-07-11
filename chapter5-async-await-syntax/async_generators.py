# Asynchronous generators can be used to produce a sequence of asynchronous results
# Useful for when dealing with large amounts of data (you can get them in chunks)

import asyncio

async def async_generator():
    for i in range(3):
        await asyncio.sleep(0.5)
        yield i
        
async def main():
    async for value in async_generator():
        print(value)