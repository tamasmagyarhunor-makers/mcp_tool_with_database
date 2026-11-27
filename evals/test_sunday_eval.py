# An eval asks the real LLM a real question, with your real MCP server, and checks the answer.
# Unlike tests/, the LLM can answer differently each run, and every run uses some of your Gemini quota.
# Run with:  pytest evals
import asyncio

from dotenv import load_dotenv
from mcp.client import Client
from mcp.client.stdio import stdio_client

from host.chat import REPO, answer, server_params


async def ask_llm(question):
    """Ask the LLM one question, with your MCP server's tools, the same way python -m host.chat does."""
    load_dotenv(REPO / ".env")
    async with Client(stdio_client(server_params())) as mcp:
        tools = (await mcp.list_tools()).tools
        return await answer(mcp, tools, [], question)


def test_sunday_goals_and_home_wins(capsys):
    reply = asyncio.run(ask_llm(
        "How many goals were scored on Sundays in the 2022/23 Premier League, "
        "and what was the exact home-win percentage?"))
    printed = capsys.readouterr().out  # What the host printed, including the "→ tool call" lines.
    print(printed)  # Print it again, so pytest shows it to you if the eval fails.

    assert "→ tool call: weekday_stats" in printed, "The LLM answered without using the tool."
    assert "279" in reply
    assert "48.39" in reply
