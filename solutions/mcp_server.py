"""The finished MCP server. Run it from the repo root with:  python -m solutions.mcp_server"""
from mcp.server.mcpserver import MCPServer

from initials import make_initials

mcp = MCPServer("initials")


@mcp.tool()
def get_initials(name: str) -> str:
    """Get the initials of a person's full name, e.g. "Will Smith" gives "W.S"."""
    return make_initials(name)


if __name__ == "__main__":
    mcp.run()
