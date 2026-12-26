# main.py
from station import start

chat = start()
print("Ask a question. Press Enter on an empty line to stop.")
while True:
    question = input("You: ").strip()
    if not question:
        break
    turn = chat.ask(question)
    print("App:", turn.answer)
    if turn.calls:
        print("   looked up:", "; ".join(turn.calls))
print(chat)
