# project4.py
import csv

from station import start

with open("golden.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

report = []
for row in rows:
    turn = start().ask(row["question"])   # a new conversation each time, so no question helps the next one
    text = turn.answer.lower()
    refused = "i don't know" in text.replace("\u2019", "'")
    if row["expected"] == "none":
        right = refused
    else:
        right = not refused and any(words.lower() in text for words in row["expected"].split("|"))
    report.append({"right": right, "question": row["question"], "expected": row["expected"], "answer": turn.answer, "calls": len(turn.calls), "tokens": turn.tokens})

report.sort(key=lambda row: (row["right"], -row["tokens"]))   # wrong ones first, then the ones that took the most work
with open("report.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(report[0]))
    writer.writeheader()
    writer.writerows(report)

print(f"right: {sum(row['right'] for row in report)} of {len(report)}")
print(f"average tool calls: {sum(row['calls'] for row in report) / len(report):.1f}")
print("the five to read:")
for row in report[:5]:
    print(f"{'right' if row['right'] else 'WRONG'} | {row['question']} | wanted {row['expected']} | {row['answer']}")
