import asyncio
import aiohttp
from bs4 import BeautifulSoup
from aiocache import cached

async def fetch_html(session, url):
    @cached(ttl=36000)
    async def _fetch_html(url):
        async with session.get(url) as response:
            return await response.text()
    return await _fetch_html(url)

# ... rest of the code

