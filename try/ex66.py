# ex66.py
import random
import sys

FILE = sys.argv[1] if len(sys.argv) > 1 else "data/alice.txt"
random.seed(1)

with open(FILE, encoding="utf-8-sig") as f:
    words = f.read().split()

# follows["the"] counts every word that came right after "the".
follows = {}
for word, following in zip(words, words[1:]):
    counts = follows.setdefault(word, {})
    counts[following] = counts.get(following, 0) + 1

print(f"{len(words):,} words, {len(follows):,} different")
top = sorted(follows["the"].items(), key=lambda pair: -pair[1])[:5]
print("after the:", top)


def write(start, length=30, always_top=False):
    word = start
    text = [word]
    for _ in range(length):
        counts = follows.get(word)
        if not counts:
            break
        if always_top:
            word = max(counts, key=counts.get)
        else:
            word = random.choices(list(counts), weights=counts.values())[0]
        text.append(word)
    return " ".join(text)


print("always the most common word:")
print(write("the", always_top=True))
print("by chance, weighted by the counts:")
for _ in range(3):
    print("-", write("the"))
