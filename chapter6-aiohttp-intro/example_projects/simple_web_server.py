import asyncio

from aiohttp import web

async def handle(request):
    name = request.query.get('name', 'World')
    text = f'Hello, {name}'
    return web.Response(text = text)

app = web.Application()
app.router.add_get('/', handle)

if __name__ == "__main__":
    web.run_app(app, port=8080)