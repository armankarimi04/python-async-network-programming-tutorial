import asyncio
import aiohttp
from bs4 import BeautifulSoup


async def fetch_html(session, url):
    async with session.get(url) as response:
        return await response.text()
  
    
async def parse_html(html):
    soup = BeautifulSoup(html, 'html.parser')
    # Extract data from the parsed HTML, then do whatever you want with it, e.g. return it
    extracted_data = soup.contents # just as example
    return extracted_data


async def main():
    urls = ['https://exmaple.com/', 'https://example2.com/']
    async with aiohttp.ClientSession as session:
        tasks = []
        for url in urls:
            tasks.append(asyncio.create_task(fetch_html(session, url)))
        html_content = await asyncio.gather(*tasks)
        for html in html_content:
            data = await parse_html(html)
            print(data)
            
if __name__ == "__main__":
    asyncio.run(main())