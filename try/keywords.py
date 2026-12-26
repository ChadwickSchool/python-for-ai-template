# keywords.py
import json

with open("chunks.json", encoding="utf-8") as f:
    chunks = json.load(f)


def words_of(text):
    return [word.strip(".,:;?!\"'()$").lower() for word in text.split()]


# How many chunks each word is in. A word that is everywhere says nothing.
spread = {}
for chunk in chunks:
    for word in set(words_of(chunk)):
        spread[word] = spread.get(word, 0) + 1


def keyword_search(question, k=3):
    """Score each chunk by the words it shares with the question. Rare words count for more."""
    scores = []
    for number, chunk in enumerate(chunks):
        in_chunk = set(words_of(chunk))
        score = sum(1 / spread[word] for word in set(words_of(question)) if word in in_chunk)
        scores.append((number, score, chunk))
    return sorted(scores, key=lambda row: -row[1])[:k]
