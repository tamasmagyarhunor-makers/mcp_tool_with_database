# A tool is just a function, so we can test it like one.
from solutions.mcp_server import get_initials


def test_get_initials_tool():
    assert get_initials("Will Smith") == "W.S"
