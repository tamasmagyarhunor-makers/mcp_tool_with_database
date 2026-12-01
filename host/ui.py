"""How the chat looks in the terminal: coloured header blocks, your prompt, the LLM's answer, the tool calls.

The style copies a powerlevel10k "rainbow" prompt: flat coloured blocks, the time on the right,
and a green ">" where you type. You don't need to read this file to follow the chat.
"""
import os
import re
import shutil
import sys
import textwrap
from datetime import datetime

# Colours only when we print to a real terminal (not when pytest captures the output), and not if NO_COLOR is set.
COLOUR = sys.stdout.isatty() and "NO_COLOR" not in os.environ

# 256-colour numbers, the same ones as the p10k prompt.
BLUE, GREEN, YELLOW, RED, GREY, BLACK, WHITE = 4, 2, 3, 1, 7, 0, 254
PROMPT_GREEN = 76  # the ">" you type after
DIM = 242  # tool calls
YOU_TEXT = 117  # what you type: light blue, like your "you" block
LLM_TEXT = 151  # what the LLM says: light green, like its "llm" block
ERROR_TEXT = 210


def _fg(code):
    return f"\033[38;5;{code}m" if COLOUR else ""


def _bg(code):
    return f"\033[48;5;{code}m" if COLOUR else ""


BOLD = "\033[1m" if COLOUR else ""
RESET = "\033[0m" if COLOUR else ""
CLEAR_LINE = "\r\033[K" if COLOUR else ""  # Wipes the "thinking..." line before anything else is printed.


def _block(text, background, foreground):
    """One flat coloured block, e.g. " you " on blue. Gives back (coloured text, visible width)."""
    return f"{_bg(background)}{_fg(foreground)} {text} {RESET}", len(text) + 2


def _width():
    return shutil.get_terminal_size().columns


def _header(left, right):
    """A full-width line: blocks on the left, blocks on the right, spaces in between."""
    used = sum(width for _, width in left + right)
    gap = max(1, _width() - used)
    return "".join(text for text, _ in left) + " " * gap + "".join(text for text, _ in right)


def _now():
    return _block(datetime.now().strftime("%H:%M:%S"), GREY, BLACK)


def welcome(tool_names, model):
    """The first line: which tools the LLM can use, and which model it is."""
    if tool_names:
        left = [_block("tools", BLUE, WHITE), _block(" | ".join(tool_names), GREEN, BLACK)]
    else:
        left = [_block("tools", BLUE, WHITE), _block("none yet: the LLM answers on its own", YELLOW, BLACK)]
    print(_header(left, [_block(model, GREY, BLACK)]))
    print(f'{_fg(DIM)}Ask a question, or type "exit" to quit.{RESET}')


def ask_question():
    """Shows your header and the ">" prompt, and gives back what you typed."""
    print()
    print(_header([_block("you", BLUE, WHITE)], [_now()]))
    try:
        return input(f"{_fg(PROMPT_GREEN)}{BOLD}>{RESET} {_fg(YOU_TEXT)}")
    finally:
        print(RESET, end="", flush=True)  # Stop colouring your text once you press Enter (or Ctrl-C / Ctrl-D).


def llm_header(model):
    print()
    print(_header([_block("llm", GREEN, BLACK), _block(model, GREY, BLACK)], [_now()]))


def thinking():
    """A "thinking..." line while we wait for the LLM. The next thing we print wipes it."""
    if COLOUR:
        print(f"{CLEAR_LINE}  {_fg(DIM)}thinking...{RESET}", end="", flush=True)


def tool_call(text):
    print(f"{CLEAR_LINE}  {_fg(DIM)}→ tool call: {text}{RESET}")


def tool_result(text):
    print(f"{CLEAR_LINE}  {_fg(DIM)}← result: {text}{RESET}")


def tool_error(text):
    print(f"{CLEAR_LINE}  {_fg(ERROR_TEXT)}← error: {text}{RESET}")


def reply(text):
    """The LLM's answer: indented, wrapped to the terminal, with **bold** shown as bold."""
    print(CLEAR_LINE, end="")
    width = max(20, _width() - 4)
    for line in text.strip().splitlines() or [""]:
        if line.lstrip().startswith(("* ", "- ")):  # A markdown list item: keep its indent when it wraps.
            indent = " " * (len(line) - len(line.lstrip()))
            line = indent + "- " + line.lstrip()[2:]
            wrapped = textwrap.wrap(line, width, subsequent_indent=indent + "  ") or [""]
        else:
            wrapped = textwrap.wrap(line, width) or [""]
        for part in wrapped:
            part = re.sub(r"\*\*(.+?)\*\*", f"{BOLD}\\1{RESET}{_fg(LLM_TEXT)}", part)
            print(f"  {_fg(LLM_TEXT)}{part}{RESET}")


def error(message):
    print(CLEAR_LINE, end="")
    print(f"  {_bg(RED)}{_fg(YELLOW)} error {RESET} {_fg(ERROR_TEXT)}{message}{RESET}")
