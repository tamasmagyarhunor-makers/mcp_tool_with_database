import pytest

from football import stats


def make_match(day, home, away):
    """A tiny fake match, so tests don't depend on the real data file."""
    return {"date": day, "team1": "Home FC", "team2": "Away FC", "score": {"ht": [0, 0], "ft": [home, away]}}


# 2024-08-18 is a Sunday, 2024-08-17 is a Saturday.
MATCHES = [
    make_match("2024-08-18", 2, 1),  # Sunday, home win
    make_match("2024-08-18", 0, 3),  # Sunday, away win
    make_match("2024-08-18", 1, 1),  # Sunday, draw
    make_match("2024-08-18", 4, 0),  # Sunday, home win
    make_match("2024-08-17", 5, 5),  # Saturday
]


def test_total_goals():
    assert stats.total_goals(MATCHES) == 22


def test_matches_on_only_keeps_that_day():
    assert len(stats.matches_on(MATCHES, "Sunday")) == 4
    assert len(stats.matches_on(MATCHES, "Saturday")) == 1


def test_matches_on_ignores_case_and_spaces():
    assert len(stats.matches_on(MATCHES, "  sunday ")) == 4


def test_matches_on_rejects_a_made_up_day():
    with pytest.raises(ValueError):
        stats.matches_on(MATCHES, "Funday")


def test_results():
    assert stats.results(MATCHES[:4]) == {"home_wins": 2, "draws": 1, "away_wins": 1}


def test_weekday_stats():
    assert stats.weekday_stats(MATCHES, "Sunday") == {
        "weekday": "Sunday",
        "matches": 4,
        "total_goals": 12,
        "home_wins": 2,
        "draws": 1,
        "away_wins": 1,
        "home_win_percentage": 50.0,
    }


def test_weekday_stats_with_no_matches_that_day():
    result = stats.weekday_stats(MATCHES, "Monday")
    assert result["matches"] == 0
    assert result["home_win_percentage"] == 0.0
