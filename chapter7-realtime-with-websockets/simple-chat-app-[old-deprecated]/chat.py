# This 

import asyncio
from aiohttp import web, websockets


clients = set()


async def handle_websocket(request):
    ws = await websockets.WSClose(request)
    clients.add(ws)
    try:
        async for message in ws:
            for client in clients:
                if client != ws:
                    await client.send_str(message)
    finally:
        clients.remove(ws)
        

app = web.Application()
app.router.add_route('GET', '/ws', handle_websocket)

web.run_app(app, port=8080)