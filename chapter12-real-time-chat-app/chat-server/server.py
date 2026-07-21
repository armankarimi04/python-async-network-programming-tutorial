import asyncio
import websockets

clients = set()

async def handle_websocket(websocket, path):
    async for message in websocket:
        if message == "quit":
            await websocket.close()
            break
        for client in clients:
            if client != websocket:
                await client.send(message)
    clients.remove(websocket)
    
    
async def main():
    async with websockets.serve(handle_websocket, "localhost", 8765):
        print("Server started")
        await asyncio.Future() # Run forever
        
        
if __name__ == "__main__":
    asyncio.run(main())