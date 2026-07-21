import asyncio
import websockets
import json
from collections import defaultdict

clients = set()
user_rooms = defaultdict(set)

async def authenticate(websocket):
    # Authentication mechanism
    return websocket

async def handle_websocket(websocket, path):
    # Authentication logic
    user = await authenticate(websocket)
    if not user:
        await websocket.close(code=1008, reason="Unauthorized")
        return
    clients.add(websocket)
    
    # Join a room
    await websocket.send("Welcome to the chat.")
    
    async for message in websocket:
        # Process message based on content (e.g. private message, room join/leave)
        # ...
        pass
    
    clients.remove(websocket)
    # Leave rooms
    
    

# Don't know where to put this ??
async def send_message(message, recipients):
    for client in clients:
        if client in recipients:
            await client.send(json.dumps(message))