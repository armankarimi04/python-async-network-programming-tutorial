import asyncio, aiohttp

async def fetch_with_retry(session, url, max_retries=3):
    for attempt in range(max_retries):
        try:
            async with session.get(url) as response:
                response.raise_for_status()
                return await response.text()
        except (aiohttp.ClientError, TimeoutError) as e:
            if attempt < max_retries - 1:
                await asyncio.sleep(1)
            else:
                raise