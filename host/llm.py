"""Everything to do with the LLM is in this file, so it's the only file to change to use a different model.

It uses Google's Gemini. The API key and the model name come from .env.
"""
import functools
import os

from google import genai
from google.genai import types


@functools.cache
def _gemini():
    """The Gemini client, made the first time it's needed (after .env is loaded)."""
    return genai.Client(api_key=os.environ["GEMINI_API_KEY"])


def user_message(text):
    """Your question, in the form Gemini expects."""
    return types.Content(role="user", parts=[types.Part.from_text(text=text)])


def tool_results_message(results):
    """Tool results, given as a list of (tool name, {"result": ...} or {"error": ...}), in the form Gemini expects."""
    return types.Content(role="user", parts=[
        types.Part.from_function_response(name=name, response=response) for name, response in results
    ])


async def ask(history, mcp_tools):
    """Send the conversation so far, and the MCP server's tools, to Gemini.

    Gives back (message, text, tool_calls):
    - message: Gemini's reply, to add to the history exactly as it is
    - text: what Gemini said (can be empty when it only asks for tools)
    - tool_calls: a list of (tool name, arguments) that Gemini wants us to call
    """
    # All the LLM ever sees of a tool: its name, its description (the docstring) and its parameters (the type hints).
    declarations = [
        types.FunctionDeclaration(name=tool.name, description=tool.description,
                                  parameters_json_schema=tool.input_schema)
        for tool in mcp_tools
    ]
    config = types.GenerateContentConfig(
        tools=[types.Tool(function_declarations=declarations)] if declarations else None,
        # Don't let the SDK call tools by itself: chat.py does it, so we can see every call.
        automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
    )
    response = await _gemini().aio.models.generate_content(
        model=os.environ["LLM_MODEL"], contents=history, config=config)

    if not response.candidates or response.candidates[0].content is None:
        no_answer = "(The model gave no answer.)"
        return types.Content(role="model", parts=[types.Part.from_text(text=no_answer)]), no_answer, []

    message = response.candidates[0].content
    text = "".join(part.text for part in message.parts or [] if part.text and not part.thought)
    tool_calls = [(call.name, call.args or {}) for call in response.function_calls or []]
    return message, text, tool_calls
