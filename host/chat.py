"""The chat host. You ask a question, the LLM answers, and on the way it can use the tools of an MCP server.

Run it from the repo root with:  python -m host.chat
Which MCP server it starts is set in host_config.json.
"""
import asyncio
import json
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from mcp.client import Client
from mcp.client.stdio import StdioServerParameters, stdio_client

from host import llm

REPO = Path(__file__).resolve().parent.parent
MAX_TOOL_ROUNDS = 5  # How many times in a row the LLM may ask for tools before we stop it.


def server_params():
    """How to start the MCP server, read from host_config.json."""
    config = json.loads((REPO / "host_config.json").read_text())
    command = config["command"]
    if command == "python":
        command = sys.executable  # The Python running this host, so the server has the same packages installed.
    return StdioServerParameters(command=command, args=config["args"], cwd=REPO)


def show(value):
    """A value the way you'd write it in Python, e.g. "Will Smith" with its quotes."""
    return json.dumps(value, ensure_ascii=False)


async def call_tool(mcp, name, args):
    """Call one tool through the MCP client, printing the call and what comes back."""
    print(f"  → tool call: {name}({', '.join(f'{key}={show(value)}' for key, value in args.items())})")
    try:
        result = await mcp.call_tool(name, args)
        text = "\n".join(part.text for part in result.content if part.type == "text")
        failed = result.is_error
    except Exception as error:  # pylint: disable=broad-exception-caught  # e.g. the LLM made up a tool name
        text, failed = str(error), True

    if failed:
        print(f"  ← error: {text}")
        return name, {"error": text}
    print(f"  ← result: {show(text)}")
    return name, {"result": text}


async def answer(mcp, tools, history, question):
    """The LLM's answer to your question. Whenever it asks for tools, we call them and send it the results."""
    history.append(llm.user_message(question))
    for _ in range(MAX_TOOL_ROUNDS):
        message, text, tool_calls = await llm.ask(history, tools)
        history.append(message)
        if not tool_calls:
            return text
        results = [await call_tool(mcp, name, args) for name, args in tool_calls]
        history.append(llm.tool_results_message(results))
    return f"(Stopped: the LLM asked for tools {MAX_TOOL_ROUNDS} times in a row.)"


async def main():
    load_dotenv(REPO / ".env")
    missing = [name for name in ("GEMINI_API_KEY", "LLM_MODEL") if not os.environ.get(name)]
    if missing:
        sys.exit(f"Missing from .env: {', '.join(missing)}. Copy .env.example to .env and fill it in.")

    # Start the MCP server as a subprocess and connect to it.
    async with Client(stdio_client(server_params())) as mcp:
        tools = (await mcp.list_tools()).tools
        if tools:
            print("Tools from your MCP server:", ", ".join(tool.name for tool in tools))
        else:
            print("Your MCP server has no tools yet, so the LLM will answer on its own.")
        print('Ask a question, or type "exit" to quit.')

        history = []  # The whole conversation, so the LLM remembers earlier questions.
        while True:
            question = (await asyncio.to_thread(input, "\nyou> ")).strip()
            if question == "exit":
                break
            if not question:
                continue
            start = len(history)
            try:
                reply = await answer(mcp, tools, history, question)
            except Exception as error:  # pylint: disable=broad-exception-caught  # e.g. a wrong API key
                del history[start:]  # Forget the failed question, so the next one starts clean.
                print(f"\nSomething went wrong talking to the LLM: {error}")
                continue
            print(f"\nllm> {reply}")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, EOFError):  # Ctrl-C or Ctrl-D
        print()
