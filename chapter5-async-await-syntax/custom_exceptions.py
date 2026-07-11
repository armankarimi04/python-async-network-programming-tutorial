# Creating custom exceptions can provide more specific error information

import asyncio

class NetworkError(Exception):
    pass

async def fetch_data(url):
    try:
        await asyncio.sleep(1)
        return {'data': "fetched"}
    except ConnectionError:
        raise NetworkError("Connection failed")