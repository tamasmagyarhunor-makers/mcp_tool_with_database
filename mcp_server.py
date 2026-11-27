"""Your MCP server. It lets an LLM use your make_initials() function as a tool.

Run it from the repo root with:  python -m mcp_server
It won't print anything. It waits for an MCP client (the Inspector or the chat host) to talk to it.
"""
from mcp.server.mcpserver import MCPServer
import json

from initials import make_initials  # You'll use this in your tool.

# Create the server and give it a name.
mcp = MCPServer("initials")


with open("premier_league.json") as f:
    MATCHES = json.load(f)["matches"]

@mcp.tool()
def total_goals() -> int:
    """
    Total number of goals scored in the whole season.
    """
    total = 0
    for match in MATCHES:
        home, away = match["score"]["ft"]
        total += home + away
    return total

@mcp.tool()
def get_initials(name: str) -> str:
    """
    Get the initials of a person's full name, e.g. "Will Smith" gives "W.S"
    """
    return make_initials(name)


# TODO: write your tool here.
#   1. Write a function with a clear name that takes a name and returns its initials.
#   2. Give its argument a type hint, and give the function a one-line docstring.
#   3. Inside it, call make_initials() and return the result.
#   4. Put @mcp.tool() on the line above it, so the server shares it as a tool.


# Start the server. It talks over stdin/stdout ("stdio").
if __name__ == "__main__":
    mcp.run()
