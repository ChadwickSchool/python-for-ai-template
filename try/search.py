# search.py
import json
import sys

import numpy as np

from vectors import embed

index = np.load("index.npy")
with open("chunks.json", encoding="utf-8") as f:
    chunks = json.load(f)


def search(question, k=3):
    """The k chunks closest in meaning: a list of (number, score, text)."""
    scores = index @ embed([question])[0]
    best = np.argsort(scores)[::-1][:k]
    return [(int(place), float(scores[place]), chunks[place]) for place in best]


if __name__ == "__main__":
    for number, score, text in search(" ".join(sys.argv[1:])):
        print(f"{score:.3f} [{number}] {text[:70]!r}")
