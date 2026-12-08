"""Small sample with basic data processing."""
def clean_values(values):
    cleaned = []
    for value in values:
        if value is not None:
            cleaned.append(value)
    return cleaned


def average(values):
    if not values:
        return 0
    return sum(values) / len(values)
