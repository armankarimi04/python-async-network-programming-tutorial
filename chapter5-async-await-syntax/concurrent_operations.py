import asyncio


async def fetch_data(url: str):
    try:
        await asyncio.sleep(1)
        return {'data': url}
    except Exception as e:
        print(f"Error fetching data from {url}: {e}")
        raise


async def main():
    try:
        urls = [
            "https://api1.example.com/",
            "https://api2.example.com/"
        ]
        # multiple await calls run by gather()
        tasks = [asyncio.create_task(fetch_data(url)) for url in urls]
        results = await asyncio.gather(*tasks)
        
        # single await call
        data = await fetch_data(url="https://example.com/")
    except Exception as e:
        print(f"Error in main function: {e}")
    
    print(results)
    

    