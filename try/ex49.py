# ex49.py
import sys

import numpy as np

from vectors import embed

with open("data/sentences.txt", encoding="utf-8") as f:
    sentences = [line.strip() for line in f]
table = np.load("sentences.npy")

question = " ".join(sys.argv[1:]) or "Did bad weather change anyone's travel plans?"
print("Q:", question)
scores = table @ embed([question])[0]
for place in np.argsort(scores)[::-1][:4]:
    shared = set(question.lower().strip("?").split()) & set(sentences[place].lower().strip(".").split())
    print(f"{scores[place]:.3f} {sentences[place]}  shared words: {sorted(shared)}")
worst = scores.argmin()
print(f"last: {scores[worst]:.3f} {sentences[worst]}")
