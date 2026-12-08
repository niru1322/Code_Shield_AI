"""Simple markdown heading parser."""
def extract_headings(text):
    headings = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            headings.append(stripped.lstrip("# "))
    return headings
