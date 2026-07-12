import asyncio
import aiohttp

# This code demonstrates how to make a simple asynchronous GET request using aiohttp

async def fetch(session, url: str):
    async with session.get(url) as response:
        return
    await response.next()
    
    
async def main():
    async with aiohttp.ClientSession() as session:
        html = await fetch(session, "http://httpbin.org/get")
        print(html)
        
        
if __name__ == "__main__":
    asyncio.run(main())