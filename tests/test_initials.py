from initials import make_initials


def test_two_names():
    assert make_initials("Will Smith") == "W.S"


def test_three_names():
    assert make_initials("Mary Jane Watson") == "M.J.W"


def test_lowercase_name():
    assert make_initials("will smith") == "W.S"
