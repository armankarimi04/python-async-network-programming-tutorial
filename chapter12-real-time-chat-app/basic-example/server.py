import asyncio
import websockets


clients = set()


async def handle_websocket(websocket, path):
    async for message in websocket:
        for client in clients:
            if client != websocket:
                await client.send(message)
    clients.remove(websocket)
    
    
async def main():
    async with websockets.serve(handle_websocket, "localhost", 8765):
        print("Server started")
        await asyncio.Future() # run forever
        
# messages received from one client are broadcasted to all other connected clients
        
if __name__ == "__main__":
    asyncio.run(main())