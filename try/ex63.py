# ex63.py
from station import start

chat = start()
for question in ("What does a guest pay for the boat?", "And for four of them?", "What did I ask you first?"):
    turn = chat.ask(question)
    print("Q:", turn.question)
    print("  used:", turn.calls)
    print("A:", turn.answer)
print(chat)
print(chat.turns[1])
print(len(chat.messages), "items in messages")
