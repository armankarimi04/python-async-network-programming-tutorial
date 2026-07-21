import asyncio
import unittest
from unittest.mock import AsyncMock


async def might_raise():
    raise ValueError("Error")

class TestErrorHandling(unittest.IsolatedAsyncioTestCase):
    async def test_error_handling(self):
        with self.assertRaises(ValueError):
            await might_raise()
            
            
if __name__ == "__main__":
    unittest.main()