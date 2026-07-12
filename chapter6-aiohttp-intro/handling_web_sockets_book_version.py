# Aiohttp also supports WebSocket connections for real-time communication
# (aiohttp has version conflict for this snippet, book is probably older)

import asyncio
from aiohttp import web, websockets

async def websocket_handler(request):
    ws = await websockets.WSClose(request)
    async for message in ws:
        print(f"Received message: {message}")
        await ws.send_str(f"Echo: {message}")
        
        
app = web.Application()
app.router.add_route('GET', '/ws', websocket_handler)

web.run_app(app, port=8080)
    