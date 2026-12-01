# MCP: Premier League stats

LLMs predict the next word. They don't count, filter or divide, so ask one for an exact number from a big dataset and it will make one up. Here we give the LLM **tools** that do the maths in Python and hand back the real answer.

## What's in here

| File | What it is |
|---|---|
| `data/` | The match data: every 2022/23 Premier League match as JSON. |
| `football/` | The business logic. Plain Python functions, no MCP. `data.py` loads a season, `stats.py` does the maths. |
| `mcp_server.py` | Thin MCP tools that call `football/` and return the answer. |
| `host/` | The chat program you talk to. Don't edit it. |
| `host_config.json` | Tells the chat program which MCP server to start. |
| `tests/` | Tests you can run with `pytest`. |
| `evals/` | Evals: checks that the real LLM uses your tools and gets the right answer. |

## Setup

You need:

- Python 3.11 or newer
- Node.js (for the MCP Inspector in Step 1)
- A Gemini API key, free from https://aistudio.google.com/apikey

```bash
git clone <this repo s URL>
cd <this repo s folder>
./setup.sh
source venv/bin/activate
```

Then open `.env` and paste your key after `GEMINI_API_KEY=`.

Run `source venv/bin/activate` again each time you open a new terminal.

## Step 1: Try your tool by hand with the MCP Inspector

The Inspector is a web page where you can call your tool yourself. No AI is involved yet.

```bash
npx @modelcontextprotocol/inspector python mcp_server.py
```

A page opens in your browser. Then:

1. Click **Connect**.
2. Go to the **Tools** tab and click **List Tools**. You should see `total_goals` and `weekday_stats`, with their descriptions.
3. Click `weekday_stats`, type `Sunday` and click **Run Tool**.
4. You should get back 93 matches, 279 goals and a home-win percentage of 48.39.

Press Ctrl+C in the terminal to stop the Inspector.

## Step 2: Chat with it

```bash
python -m host.chat
```

Ask: *How many total goals were scored in matches played on Sundays during the 2022/23 Premier League season, and what was the exact home-win percentage for those Sunday games?* You should see something like this:

```
you> How many total goals were scored in matches played on Sundays ...
  → tool call: weekday_stats(weekday="Sunday")
  ← result: {"season": "English Premier League 2022/23", "weekday": "Sunday", "matches": 93, "total_goals": 279, ...}

llm> 279 goals were scored in the 93 Sunday matches, and the home team won 48.39% of them.
```

The `→` and `←` lines show the AI using your tool. If they're missing, the AI answered on its own without your tool.

Type `exit` to quit.

To see the LLM without its tools, put a `#` in front of each `@mcp.tool()` line in `mcp_server.py`, restart the chat and ask the same question. It will still answer confidently, but the numbers will be wrong.

## How it fits together

```
you
 ↓  "How many goals were scored on Sundays?"
host (python -m host.chat). The LLM lives here and decides to use a tool.
 ↓
MCP client (part of the host). It sends the tool call on.
 ↓
MCP server (mcp_server.py). A thin wrapper.
 ↓
business logic: football.stats.weekday_stats(matches, "Sunday")
```

The answer travels back up the same way, and the LLM uses it in its reply.

The LLM never sees your code. It only sees your tool's **name**, its **docstring** and its **type hints**, and uses them to decide when and how to call it.

## Tests

```bash
pytest
```

## Evals

A test checks your code, and it gives the same result every time. An **eval** checks the whole thing: it asks the real LLM a question, lets it use your MCP server, and checks the answer. LLMs can answer differently each time, so an eval can pass on one run and fail on the next.

Run them:

```bash
pytest evals
```

Plain `pytest` skips them, because each eval uses some of your free Gemini quota. Run them only when you change a tool's name, docstring or type hints.

`evals/test_sunday_eval.py` checks two things:

1. The LLM called `weekday_stats`.
2. Its reply contains the real numbers, `279` and `48.39`.

To write your own eval, copy that test function and change three things: the question, the tool you expect the LLM to call, and the numbers its reply should contain. Get the right numbers from `tests/` or the Inspector, not from the LLM. Keep to a few evals: the free tier has a daily limit.
