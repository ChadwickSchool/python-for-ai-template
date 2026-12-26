# ex47.py
import math

import numpy as np

with open("data/handbook.txt", encoding="utf-8") as f:
    paragraphs = [p.strip() for p in f.read().split("\n\n") if p.strip()]
boat, winter, chickens = paragraphs[2], paragraphs[4], paragraphs[18]


def count_words(text):
    counts = {}
    for word in text.lower().split():
        word = word.strip(".,:;?!\"'()")
        counts[word] = counts.get(word, 0) + 1
    return counts


def dot(a, b):
    total = 0
    for x, y in zip(a, b):
        total += x * y
    return total


def cosine(a, b):
    """1 is the same direction. 0 is nothing in common."""
    return dot(a, b) / (math.sqrt(dot(a, a)) * math.sqrt(dot(b, b)))


# One list of all the words, so that each position means the same word in every vector.
counts = [count_words(text) for text in (boat, winter, chickens)]
words = sorted(set(counts[0]) | set(counts[1]) | set(counts[2]))
vectors = [[c.get(word, 0) for word in words] for c in counts]
print(len(words), "words, so each vector has", len(vectors[0]), "numbers")
print(words[:8], vectors[0][:8])

print(f"boat and winter   {cosine(vectors[0], vectors[1]):.3f}")
print(f"boat and chickens {cosine(vectors[0], vectors[2]):.3f}")
print(f"boat and boat     {cosine(vectors[0], vectors[0]):.3f}")

# The same thing in NumPy, one line.
a, b = np.array(vectors[0]), np.array(vectors[1])
print(f"with NumPy        {a @ b / (np.linalg.norm(a) * np.linalg.norm(b)):.3f}")

shared = sorted(set(counts[0]) & set(counts[1]), key=lambda word: -counts[0][word] * counts[1][word])
print("shared by boat and winter:", shared[:8])
