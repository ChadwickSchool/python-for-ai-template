# project1.py
import csv

from corpus import by_paragraph, load

GOLDEN = "golden.csv"

with open(GOLDEN, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
chunks = by_paragraph(load())
none = [row for row in rows if row["expected"] == "none"]
problems = []

if len(rows) != 15:
    problems.append(f"{len(rows)} questions. It needs 15.")
if len(none) < 3:
    problems.append(f"{len(none)} questions with no answer in the corpus. It needs 3 or more.")
places = set()
for row in rows:
    if None in row or row["phrase"] is None:   # csv puts extra columns under None
        problems.append(f"The commas are wrong: {row['question']}")
        continue
    if row["expected"] == "none":
        continue
    homes = [number for number, chunk in enumerate(chunks) if row["phrase"] in chunk]
    if not row["phrase"] or not homes:
        problems.append(f"The phrase is not in the corpus: {row['question']}")
    elif len(homes) > 1:
        problems.append(f"The phrase is in {len(homes)} chunks. Pick a longer one: {row['question']}")
    else:
        places.add(homes[0])

print(len(rows), "questions,", len(none), "with no answer")
print("the answers are spread over", len(places), "of", len(chunks), "chunks")
print("\n".join(problems) if problems else "READY")
