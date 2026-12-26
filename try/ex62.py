# ex62.py
import sys

from agent import run
from search import search
from tools import calculate, describe, DESCRIPTIONS

RULES = (
    "You answer questions for volunteers at Tern Rock Field Station. "
    "Use search_handbook for anything about the station, and use only what it returns. "
    "If the handbook does not say, answer: I don't know."
)


def search_handbook(question):
    return "\n\n".join(f"[{number}] {text}" for number, score, text in search(question))


FUNCTIONS = {"search_handbook": search_handbook, "calculate": calculate}
TOOLS = [
    describe("search_handbook", "Search the station handbook by meaning.", question={"type": "string"}),
    DESCRIPTIONS[0],
]

QUESTIONS = sys.argv[1:] or [
    "Can I wash my clothes, and can I charge my phone at 10 at night?",
    "How many guest fares would it take to pay back a lost deposit?",
    "What is the capital of France?",
    "What is the name of the captain's boat?",
]
for question in QUESTIONS:
    answer, calls = run(question, FUNCTIONS, TOOLS, instructions=RULES)
    print("Q:", question)
    for step, name, arguments, result in calls:
        print(f"  step {step}: {name} {arguments}")
    print("A:", answer)
