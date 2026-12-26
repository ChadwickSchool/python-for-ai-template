# corpus.py
FILE = "data/handbook.txt"


def load():
    with open(FILE, encoding="utf-8-sig") as f:
        return f.read()


def fixed(text, size=400):
    """Cut every `size` characters, wherever that lands."""
    return [text[i:i + size] for i in range(0, len(text), size)]


def overlap(text, size=400, step=300):
    """Like fixed, but each chunk starts before the last one ends."""
    return [text[i:i + size] for i in range(0, len(text), step)]


def by_paragraph(text, smallest=200):
    """Cut at blank lines. A paragraph that is too short joins the next one."""
    chunks = []
    waiting = ""
    for paragraph in text.split("\n\n"):
        waiting = (waiting + "\n\n" + paragraph).strip()
        if len(waiting) >= smallest:
            chunks.append(waiting)
            waiting = ""
    if waiting:
        chunks.append(waiting)
    return chunks
