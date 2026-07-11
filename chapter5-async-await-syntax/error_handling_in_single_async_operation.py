import asyncio

async def fetch_data(url: str):
    try:
        # Simulate network call
        await asyncio.sleep(delay=1)
        return {'data': "fetched"}
    except Exception as e:
        print(f"Error fetching data: {e}")
        raise
    
    
async def main():
    try:
        data = await fetch_data("https://example.com/")
        print(data)
    except Exception as e:
        print(f"Error in main function: {e}")
        
        
if __name__ == "__main__":
    asyncio.run(main())