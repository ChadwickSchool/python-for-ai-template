# ex53.py
from rag import answer

QUESTIONS = [
    "How do I get my thirty dollars back?",
    "What happens to the food I leave in my bedroom?",
    "What is the name of the captain's boat?",
    "Who won the World Cup in 2022?",
]

for question in QUESTIONS:
    reply = answer(question)
    print("Q:", question)
    print("A:", reply["answer"])
    sent = {number: text for number, score, text in reply["results"]}
    if reply["found"]:
        print(f"   source [{reply['source']}] {sent[reply['source']].splitlines()[0]}")
    else:
        print("   no source. It was sent:", ", ".join(text.splitlines()[0] for text in sent.values()))
