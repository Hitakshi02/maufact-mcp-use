from mcp_use import MCPServer

server = MCPServer(name="Demo Server", version="1.0.0")

@server.tool(name="add", description="Add two numbers")
async def add(a: int, b: int) -> int:
    return a + b

server.run(transport="streamable-http", port=8000)
