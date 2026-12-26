# project2.py
import csv

from search import chunks, search

with open("golden.csv", newline="", encoding="utf-8") as f:
    rows = [row for row in csv.DictReader(f) if row["expected"] != "none"]

lengths = sorted(len(chunk.split()) for chunk in chunks)
print(f"{len(chunks)} chunks. Words: shortest {lengths[0]}, middle {lengths[len(lengths) // 2]}, longest {lengths[-1]}")

hits = {1: 0, 3: 0, 5: 0}
for row in rows:
    results = search(row["question"], 5)
    place = next((p for p, (number, score, text) in enumerate(results, 1) if row["phrase"] in text), None)
    for k in hits:
        hits[k] += place is not None and place <= k
    if place != 1:
        print(f"place {place}: {row['question']}")
        print("   came first:", " ".join(results[0][2].split())[:70])
for k, count in hits.items():
    print(f"right chunk in the top {k}: {count} of {len(rows)}")
