# Multiple await expressions can be chained together to create sequential asynchronous operations.

import asyncio

async def fetch_data(url: str):
    # Simulate fetching data
    await asyncio.sleep(delay=1)
    return {'data': "fetched"}

async def process_data(data):
    # Simulate processing data
    await asyncio.sleep(0.5)
    # return data.upper() # book version ? data.upper() does not work (it's a dict)
    return data['data'].upper() # my version

async def main():
    data = await fetch_data("https://example.com/")
    result = await process_data(data)
    print(result)
    
if __name__ == "__main__":
    asyncio.run(main())
    
# fetch_data() -> process_data() -> main()