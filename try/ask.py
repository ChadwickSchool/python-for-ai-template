# ask.py
from corpus import FILE
from rag import answer

print(f"Ask about {FILE}. Press Enter on an empty line to stop.")
while True:
    question = input("Q: ").strip()
    if not question:
        break
    reply = answer(question)
    print("A:", reply["answer"])
    if reply["found"]:
        text = {number: text for number, score, text in reply["results"]}.get(reply["source"], "not one of the chunks it was sent")
        print(f"   [{reply['source']}] {' '.join(text.split())[:160]}")
    else:
        score = reply["results"][0][1]
        print(f"   The closest chunk scored {score:.3f}.")
