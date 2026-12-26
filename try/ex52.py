# ex52.py
import sys

from llm import ask
from search import search

question = " ".join(sys.argv[1:]) or "I have to go home on a Wednesday. Which boat can I take?"
print("Q:", question)
print()
print("WITHOUT the handbook:", ask(f"{question} Answer in one or two sentences."))
print()

found = search(question)
for number, score, text in found:
    print(f"{score:.3f} [{number}] {text.splitlines()[0]}")
notes = "\n\n".join(text for number, score, text in found)
prompt = f"Use only these notes to answer.\n\n{notes}\n\nQuestion: {question}\nAnswer in one or two sentences."
print("WITH the handbook:", ask(prompt))
print(len(prompt.split()), "words in the prompt")
