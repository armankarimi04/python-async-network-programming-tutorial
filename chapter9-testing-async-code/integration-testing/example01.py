import asyncio
import unittest
from unittest.mock import patch

async def fetch_data(url):
    await asyncio.sleep(1)
    return {'data': 'fetched'}


async def process_data(data: dict):
    await asyncio.sleep(0.5)
    return data['data'].upper()


async def main_flow():
    data = await fetch_data('https://example.com')
    result = await process_data(data)
    return result


class TestIntegration(unittest.IsolatedAsyncioTestCase):
    async def test_integration(self):
        result = await main_flow()
        self.assertEqual(result, "FETCHED")
        
        
if __name__ == "__main__":
    unittest.main()