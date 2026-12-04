def average(grades):
    """Return the arithmetic mean of grades, or 0 if the list is empty."""
    if not grades:
        return 0
    return sum(grades) / len(grades)
