# Brief: MCP starter repo for Makers bootcamp learners

## Who you're working with

I'm Hunor, a software engineering coach at Makers. I'm building a small MCP track that runs alongside our 8-week bootcamp. My learners are complete beginners: today they are in **week 1** and know variables, functions, git and the command line. Nothing else.

How I want you to work:

- **Explain your plan before you implement.** Propose the folder structure and the key decisions first, then wait for my go-ahead.
- **Be surgical.** Build only what this brief asks for. No extra features, no "while I'm here" additions, no future-week scaffolding beyond what's listed.
- **Ask, don't assume.** If something is ambiguous or a library API has changed, stop and tell me.
- **Simplicity beats cleverness.** Learner-facing code must be readable by someone in their first week of Python.

## The big picture (context only, don't build this)

Each week, learners wrap that week's code in an MCP tool and chat to it through a host:

| Week | Core topic | MCP tool |
|---|---|---|
| 1–2 | Python foundations | functions, then a class |
| 3–4 | TDD, multiclass, mocking | evals, tool design |
| 5 | Databases | read-only repo tools, `.env` |
| 6–7 | Web/cloud apps | tools calling their Flask app over HTTP, human-in-the-loop for writes |
| 8 | Group project (Airbnb clone) | search spaces + request booking |

The key architectural idea: **the host is a separate, frozen package that learners never edit.** Each week, they write one small `mcp_server.py` that wraps their own code. Their project code stays completely separate from MCP. The wrapper is the only bridge.

Design the host so later weeks only need a different server file and config. **Do not build anything for later weeks now.**

## Today's scope

Today, together with me, learners write **one tool** that exposes an existing `make_initials()` function.

- `make_initials("Will Smith")` must return `"W.S"`
- The learner then chats with the host, e.g. *"What are the initials of Will Smith?"*, and the LLM calls the tool and answers `W.S`

## What to build

### 1. `host/`: the chat host (provided to learners, frozen)

A small command-line chat loop:

- Spawns the MCP server as a subprocess over **stdio**, using the official MCP Python SDK client.
- The server command comes from a simple config (e.g. `host_config.json` or an env var), so pointing at a different server later is a one-line change.
- Sends the user's message plus the server's tool list to the LLM.
- When the LLM requests a tool call, executes it through the MCP client and feeds the result back.
- **Uses an explicit, hand-written tool-call loop, NOT the LLM SDK's automatic function calling.** Learners must see what's happening.
- **Prints every tool call and result visibly**, e.g.:
  ```
  → tool call: make_initials(name="Will Smith")
  ← result: "W.S"
  ```
- Typing `exit` quits.

LLM:

- Default: **Gemini 2.5 Flash** via the official `google-genai` SDK.
- API key from `.env` (`GEMINI_API_KEY`), model name from `.env` too (`LLM_MODEL`), so it's swappable.
- Keep the LLM call isolated in one small module so a local model (e.g. Ollama) could be added later. **Don't add Ollama now.**

Keep the host small and well commented, aiming for around 150 lines total. Learners may peek at it in later weeks, so it should be readable, but they don't need to understand it today.

### 2. Learner area

- `initials.py`: contains `make_initials(name)`. Provide a working version; this exercise is about the MCP wrapper, not the function.
- `mcp_server.py`: **starter version with TODOs.** Set up the FastMCP server boilerplate (create the server, run over stdio) and leave a clearly marked spot where the learner writes the tool. Comments should be plain-English and short.
- `solutions/mcp_server.py`: my completed version. It should be tiny: an `@mcp.tool()` decorator, a function with a clear name, a type hint, a one-line docstring, and a call to `make_initials`.

No classes in learner-facing code, since it's week 1.

### 3. Tests

- `tests/test_initials.py`: pytest tests for `make_initials`, including `"Will Smith"` → `"W.S"`.
- `tests/test_mcp_server.py` (against the solution): call the tool function directly as a plain Python function and assert the result. This reinforces "a tool is just a function". **No evals today.**

### 4. Setup and README

- Python 3.11+, `venv` + `pip`, with a pinned `requirements.txt` (pin the `mcp` and `google-genai` versions; the MCP SDK moves fast).
- `.env.example` with `GEMINI_API_KEY` and `LLM_MODEL`.
- A one-command setup script (`setup.sh`) that creates the venv and installs deps.
- A beginner-friendly README covering:
  1. Setup
  2. **Step 1: MCP Inspector.** How to run `npx @modelcontextprotocol/inspector` against `mcp_server.py` and call the tool by hand, with no LLM involved. Note that this needs Node installed.
  3. **Step 2: Chat.** How to run the host and ask about initials.
  4. A short "how it fits together" section: **you → host (LLM lives here) → MCP client → MCP server (your wrapper) → your function → and back.** Keep it plain-English and short.

## Before you write code

1. **Check the current docs** for the MCP Python SDK (FastMCP server, stdio client) and `google-genai` function calling. Don't rely on memory; both APIs change often. Tell me which versions you're pinning.
2. Propose the folder structure and key decisions, then wait for my approval.

## Definition of done

- `./setup.sh` works on a fresh clone (macOS/Linux).
- The MCP Inspector lists the tool with its name, description and `name: str` parameter, and calling it with `"Will Smith"` returns `"W.S"`.
- Running the host with the solution server and asking *"What are the initials of Will Smith?"* shows the visible tool call and an answer containing `W.S`.
- `pytest` passes.
- The starter `mcp_server.py` runs (it starts up even with the TODO unfilled) and fails gracefully with no tools rather than crashing.

## Out of scope

Evals, multiple tools, classes, HTTP transport, auth, human-in-the-loop confirmations, Ollama/local models, a web UI, Docker. These come in later weeks.
