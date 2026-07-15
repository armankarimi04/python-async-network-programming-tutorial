# Client

import asyncio
import websockets

async def hello():
    uri = "ws://localhost:8765"
    async with websockets.connect(uri) as websocket:
        name = input("What's your name? ")
        await websocket.send(name)
        print(f"Sending: {name}")
        greeting = await websocket.recv()
        print(f"Received: {greeting}")
        
asyncio.run(hello())

# This code creates a WebSocket client that connects to the server, sends a message, and receives a response.