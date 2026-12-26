# ex41.py
import csv

LABELS = ["password", "hardware", "software", "network"]


def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


answers = {row["id"]: row["answer"] for row in read("data/answers.csv")}
rows = read("data/labeled.csv")

# table[answer][label] is how many rows have that answer and got that label.
table = {answer: {} for answer in LABELS}
wrong = []
for row in rows:
    answer, label = answers[row["id"]], row["label"]
    table[answer][label] = table[answer].get(label, 0) + 1
    if label != answer:
        wrong.append(row)

right = len(rows) - len(wrong)
print(f"accuracy {right / len(rows):.2f}")

print(f"{'answer':10}" + "".join(f"{label:>10}" for label in LABELS))
for answer in LABELS:
    print(f"{answer:10}" + "".join(f"{table[answer].get(label, 0):>10}" for label in LABELS))

print(len(wrong), "wrong:")
for row in wrong:
    print(f"  {row['label']}, not {answers[row['id']]}: {row['message']}")
