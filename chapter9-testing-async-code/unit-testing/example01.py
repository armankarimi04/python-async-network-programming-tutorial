import asyncio
import unittest
from unittest.mock import AsyncMock

async def fetch_data(url):
    # simulate fetching data
    await asyncio.sleep(1)
    return {'data': "fetched"}

class TestFetchData(unittest.IsolatedAsyncioTestCase):
    async def test_fetch_data(self):
        result = await fetch_data("https://example.com")
        self.assertEqual(result, {'data': "fetched"})
    
if __name__ == "__main__":
    unittest.main(argv=[''])