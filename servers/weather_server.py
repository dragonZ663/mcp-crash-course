from mcp.server import FastMCP

mcp = FastMCP("Weather")


@mcp.tool()
def get_weather(location: str) -> str:
    """Get weather info for location"""
    return "Hot as hell"


if __name__ == "__main__":
    mcp.run("sse")
