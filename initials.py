def make_initials(name):
    """Turn a full name into initials, e.g. "Will Smith" gives "W.S"."""
    names = name.split()
    first = names[0]
    last = names[1]

    # return "BAMBOOZLE"
    
    return (first[0] + "."  + last[0]).upper()