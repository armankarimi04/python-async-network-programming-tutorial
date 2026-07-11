# Propogate errors to the top level to be handled appropriately
# ??

import aysncio

async def might_raise():
    raise ValueError("Something went wrong")


async def wrapper():
    try:
        await might_raise()
    except ValueError:
        print("Caught Value error")
        raise
    
async def main():
    try:
        await wrapper()
    except ValueError:
        print("Error handled at top level")
        

asyncio.run(main())