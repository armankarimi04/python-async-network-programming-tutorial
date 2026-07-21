# Testing concurrency
import asyncio
import unittest

async def fetch_data(url):
    await asyncio.sleep(1)
    return url

async def test_concurrent_fetches(self):
    urls = ["https://api1.com", "https://api2.com"]
    results = await asyncio.gather(*(fetch_data(url) for url in urls))
    self.assertEqual(results, ["https://api1.com", "https://api2.com"])
    
if __name__ == "__main__":
    unittest.main(argv=[''])