# Server

import asyncio
import websockets

async def handle_connection(websocket): # removed path as second arg ?? why ??
    async for message in websocket:
        print(f"Received message: {message}")
        await websocket.send(f"You said: {message}")
        
async def main():
    async with websockets.serve(handle_connection, "localhost", 8765):
        print("Server started")
        await asyncio.Future() # run forever
        
asyncio.run(main())

# This code establishes a websocket server on port 8765.
# For each incoming connection, it creates a task to handle WebSocket connection.
# The async for loop iterates over messages received from the client and sends the echo message.