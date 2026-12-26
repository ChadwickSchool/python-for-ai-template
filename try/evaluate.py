# evaluate.py
import csv
import sys

from rag import answer


def is_right(reply, expected):
    """expected holds words the answer needs. A | between them means either one will do."""
    if expected == "none":
        return not reply["found"]
    text = reply["answer"].lower()
    return reply["found"] and any(words.lower() in text for words in expected.split("|"))


def evaluate(path, k=3):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    retrieved = right = 0
    can_be_found = sum(row["expected"] != "none" for row in rows)
    for row in rows:
        reply = answer(row["question"], k)
        hit = row["expected"] != "none" and any(row["phrase"] in text for number, score, text in reply["results"])
        good = is_right(reply, row["expected"])
        retrieved += hit
        right += good
        if not good:
            print(f"WRONG {row['question']}\n      wanted {row['expected']}, got {reply['answer']}, right chunk sent: {hit}")
    print(f"right chunk sent: {retrieved} of {can_be_found}")
    print(f"right answer: {right} of {len(rows)}")


if __name__ == "__main__":
    evaluate(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 3)
