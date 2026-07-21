import asyncio
import aiohttp

async def fetch_page(session, url):
    # ... fetch page content ...
    return {}


async def scrape_paginated_content(base_url, next_page_link_selector):
    current_page = base_url
    while current_page:
        html = await fetch_page(session, current_page)
        # Parse html, extract data
        next_page_link = extract_next_page_link(html, next_page_link_selector)
        current_page = next_page_link if next_page_link else None