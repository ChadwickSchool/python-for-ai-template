# ex38.py
from llm import FAST, ask

TASK = "Label this request to a field station P1, P2, or P3. P1 is the most urgent. Reply with the label only."
EXAMPLES = """Request: The generator will not start.
Label: P1

Request: The counting sheets are missing page 2.
Label: P2

Request: My pillow is flat.
Label: P3

Request: I am homesick and I want to call my sister.
Label: P3"""

with open("data/requests.txt", encoding="utf-8") as f:
    requests = [line.strip() for line in f]

different = 0
print(" # zero few")
for number, request in enumerate(requests, 1):
    zero = ask(f"{TASK}\n\nRequest: {request}\nLabel:", reasoning=FAST)
    few = ask(f"{TASK}\n\n{EXAMPLES}\n\nRequest: {request}\nLabel:", reasoning=FAST)
    different += zero != few
    print(f"{number:>2} {zero:4} {few:3} {request}")
print(different, "of", len(requests), "labels changed")
