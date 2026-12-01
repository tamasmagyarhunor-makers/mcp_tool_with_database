"""Your MCP server. It lets an LLM use the football stats in football/stats.py as tools.

Run it from the repo root with:  python -m mcp_server
It won't print anything. It waits for an MCP client (the Inspector or the chat host) to talk to it.

Each tool here is a thin wrapper: it takes what the LLM sends, calls the real
logic in football/, and returns the answer. No maths happens in this file.
"""
from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

from football import stats
from football.data import load_season

# Create the server and give it a name.
mcp = MCPServer("premier-league")

# Load the season once, when the server starts.
SEASON = load_season()


# @mcp.tool()
# def total_goals() -> dict:
#     """Total number of goals scored in the whole Premier League season."""
#     return {
#         "season": SEASON["name"],
#         "total_goals": stats.total_goals(SEASON["matches"]),
#     }


# @mcp.tool()
# def weekday_stats(weekday: str) -> dict:
#     """Goals and home win / draw / away win counts for all Premier League matches played on one day of the week, e.g. "Sunday"."""
#     try:
#         result = stats.weekday_stats(SEASON["matches"], weekday)
#     except ValueError as error:
#         # ToolError sends our message to the LLM, so it can fix its mistake and try again.
#         # Any other error only shows the LLM "Error executing tool".
#         raise ToolError(str(error)) from error
#     return {"season": SEASON["name"], **result}


# Start the server. It talks over stdin/stdout ("stdio").
if __name__ == "__main__":
    mcp.run()
