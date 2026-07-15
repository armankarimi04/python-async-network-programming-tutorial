# This code creates a websocket endpoint that continously sends random data to connected clients

import asyncio
import random

from aiohttp import web, websockets

async def data_stream(ws):
    while True:
        data = random.random()
        await ws.send_str(str(data))
        await asyncio.sleep(1)
        
async def websocket_handler(request):
    ws = await websockets.WSClose(request)
    asyncio.create_task(data_stream(ws))
    await ws.close()
    
app = web.Application()
app.router.add_route('GET', '/stream', websocket_handler)

web.run_app(app, port=8080)