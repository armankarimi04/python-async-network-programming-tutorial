import asyncio
import aiohttp
from bs4 import BeautifulSoup


async def fetch_html(session, url):
    async with session.get(url) as response:
        return await response.text()
    
    
async def parse_html(html):
    soup = BeautifulSoup(html, 'html.parser')
    # Extract desired data from parsed HTML
    
    
async def main():
    urls = [
        "https://example.com",
        "https://example2.com"
    ]
    
    async with aiohttp.ClientSession() as session:
        tasks = []
        for url in urls:
            tasks.append(asyncio.create_task(fetch_html(session, url)))
        htmls = await asyncio.gather(*tasks)
        for html in htmls:
            await parse_html(html)
         
   
if __name__ == "__main__":
    asyncio.run(main())
    