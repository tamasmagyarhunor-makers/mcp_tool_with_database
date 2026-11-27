# A tool is just a function, so we can test it like one.
# These run against the real season file, so the numbers are the real answers.
import pytest
from mcp.server.mcpserver.exceptions import ToolError

from mcp_server import total_goals, weekday_stats


def test_sunday_stats_tool():
    assert weekday_stats("Sunday") == {
        "season": "English Premier League 2022/23",
        "weekday": "Sunday",
        "matches": 93,
        "total_goals": 279,
        "home_wins": 45,
        "draws": 18,
        "away_wins": 30,
        "home_win_percentage": 48.39,
    }


def test_total_goals_tool():
    assert total_goals() == {"season": "English Premier League 2022/23", "total_goals": 1084}


def test_bad_weekday_gives_the_llm_a_helpful_error():
    with pytest.raises(ToolError, match="not a day of the week"):
        weekday_stats("Funday")
