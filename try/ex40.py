# ex40.py
import csv

from llm import FAST, ask
from prompts import label_prompt

LABELS = ["password", "hardware", "software", "network"]

with open("data/messages.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

counts = {}
for number, row in enumerate(rows, 1):
    label = ask(label_prompt(row["message"], LABELS), reasoning=FAST).strip().lower()
    if label not in LABELS:
        label = "other"
    row["label"] = label
    counts[label] = counts.get(label, 0) + 1
    if number % 20 == 0:
        print(number, "done")

with open("data/labeled.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "message", "label"])
    writer.writeheader()
    writer.writerows(rows)

print(counts)
for row in rows[:5]:
    print(row["label"], "|", row["message"])
