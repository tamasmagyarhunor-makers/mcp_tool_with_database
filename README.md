# MCP Week 1: Make Initials

You've written a function, `make_initials()`. Today you'll turn it into a **tool** that an AI can use.

## What's in here

| File | What it is |
|---|---|
| `initials.py` | The `make_initials()` function. It already works. |
| `mcp_server.py` | **The file you edit today.** It wraps your function as an MCP tool. |
| `host/` | The chat program you talk to. Don't edit it. |
| `host_config.json` | Tells the chat program which MCP server to start. |
| `solutions/` | A finished version, for when you're stuck. |
| `tests/` | Tests you can run with `pytest`. |

## Setup

You need:

- Python 3.11 or newer
- Node.js (for the MCP Inspector in Step 1)
- A Gemini API key, free from https://aistudio.google.com/apikey

```bash
git clone <this repo's URL>
cd <this repo's folder>
./setup.sh
source venv/bin/activate
```

Then open `.env` and paste your key after `GEMINI_API_KEY=`.

Run `source venv/bin/activate` again each time you open a new terminal.

## Your task

Open `mcp_server.py` and follow the TODO. You'll write one small function with `@mcp.tool()` above it.

## Step 1: Try your tool by hand with the MCP Inspector

The Inspector is a web page where you can call your tool yourself. No AI is involved yet.

```bash
npx @modelcontextprotocol/inspector python mcp_server.py
```

A page opens in your browser. Then:

1. Click **Connect**.
2. Go to the **Tools** tab and click **List Tools**. You should see your tool, its description and its `name` parameter.
3. Click your tool, type `Will Smith` and click **Run Tool**.
4. You should get back `W.S`.

Press Ctrl+C in the terminal to stop the Inspector.

## Step 2: Chat with it

```bash
python -m host.chat
```

Ask: *What are the initials of Will Smith?* You should see something like this:

```
you> What are the initials of Will Smith?
  → tool call: get_initials(name="Will Smith")
  ← result: "W.S"

llm> The initials of Will Smith are W.S.
```

The `→` and `←` lines show the AI using your tool. If they're missing, the AI answered on its own without your tool.

Type `exit` to quit.

To chat with the finished version instead, change `"mcp_server"` to `"solutions.mcp_server"` in `host_config.json`.

## How it fits together

```
you
 ↓  "What are the initials of Will Smith?"
host (python -m host.chat). The LLM lives here and decides to use your tool.
 ↓
MCP client (part of the host). It sends the tool call on.
 ↓
MCP server (mcp_server.py). Your wrapper.
 ↓
your function: make_initials("Will Smith")
```

The answer `"W.S"` travels back up the same way, and the LLM uses it in its reply.

The LLM never sees your code. It only sees your tool's **name**, its **docstring** and its **type hints**, and uses them to decide when and how to call it.

## Tests

```bash
pytest
```
