"""Toy string generator for analyzer testing only; not for real credentials."""
def make_sample(length=8):
    alphabet = "abcdef012345"
    result = ""
    for index in range(length):
        result += alphabet[index % len(alphabet)]
    return result
