# When dealing with async gather, errors from individual tasks are collected in a list.
# Errors can be accessed using the exceptions attribute

# SOMETHING WRONG ABOUT THIS EXAMPLE

import asyncio

async def might_raise():
    print("Called")
    raise ValueError("Something went wrong")

async def main():
    try:
        results = await asyncio.gather(
            might_raise(),
            might_raise(),
            might_raise()
        )
        print("Results: ", results)
        
    except Exception as e:
        print(f"Unexpected errors: {e}")
        
    else:
        for result, error in zip(results, results.exceptions):
            if error:
                print(f"Error in task: {error}")
            else:
                print(f"Result: {result}")
                
                
if __name__ == "__main__":
    asyncio.run(main())