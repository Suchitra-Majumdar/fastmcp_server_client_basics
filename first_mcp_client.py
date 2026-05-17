import asyncio
from fastmcp import Client

client = Client("http://localhost:8000/mcp")

async def test_add(a: int,b:int)->int:
    async with client:
        result = await client.call_tool("add", {"a": a,"b": b})
        print(result)

asyncio.run(test_add(3, 5))