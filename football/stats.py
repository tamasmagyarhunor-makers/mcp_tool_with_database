"""The business logic: answers questions about a list of matches.

Nothing in here knows about MCP or LLMs. These are plain functions,
so you can test them and reuse them anywhere.

Each match looks like:
    {"date": "2024-08-16", "team1": "Manchester United FC", "team2": "Fulham FC",
     "score": {"ht": [0, 0], "ft": [1, 0]}}
team1 is the home team, and "ft" is the full-time score as [home goals, away goals].
"""
from datetime import date

WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def goals_in(match: dict) -> int:
    """Total goals in one match, both teams together."""
    home, away = match["score"]["ft"]
    return home + away


def weekday_of(match: dict) -> str:
    """The day of the week a match was played on, e.g. "Sunday"."""
    return WEEKDAYS[date.fromisoformat(match["date"]).weekday()]


def total_goals(matches: list[dict]) -> int:
    """Total goals across all the given matches."""
    return sum(goals_in(match) for match in matches)


def matches_on(matches: list[dict], weekday: str) -> list[dict]:
    """Only the matches played on the given day of the week."""
    day = weekday.strip().capitalize()
    if day not in WEEKDAYS:
        raise ValueError(f"'{weekday}' is not a day of the week. Use a full day name like 'Sunday'.")
    return [match for match in matches if weekday_of(match) == day]


def results(matches: list[dict]) -> dict:
    """How many matches ended in a home win, a draw or an away win."""
    home_wins = draws = away_wins = 0
    for match in matches:
        home, away = match["score"]["ft"]
        if home > away:
            home_wins += 1
        elif home < away:
            away_wins += 1
        else:
            draws += 1
    return {"home_wins": home_wins, "draws": draws, "away_wins": away_wins}


def percentage(part: int, whole: int) -> float:
    """part as a percentage of whole, rounded to 2 decimals. 0.0 if whole is 0."""
    if whole == 0:
        return 0.0
    return round(100 * part / whole, 2)


def weekday_stats(matches: list[dict], weekday: str) -> dict:
    """Goals and results for every match played on one day of the week."""
    played = matches_on(matches, weekday)
    counts = results(played)
    return {
        "weekday": weekday.strip().capitalize(),
        "matches": len(played),
        "total_goals": total_goals(played),
        **counts,
        "home_win_percentage": percentage(counts["home_wins"], len(played)),
    }
