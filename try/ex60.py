# ex60.py
import json
import sys

from llm import MODEL, client, log
from tools import DESCRIPTIONS, FUNCTIONS


def run(question):
    messages = [{"role": "user", "content": question}]
    while True:
        response = client.responses.create(model=MODEL, input=messages, tools=DESCRIPTIONS)
        log(MODEL, response.usage.input_tokens, response.usage.output_tokens)
        messages += response.output
        calls = [item for item in response.output if item.type == "function_call"]
        if not calls:
            return response.output_text
        for call in calls:
            result = FUNCTIONS[call.name](**json.loads(call.arguments))
            print(f"  {call.name} {call.arguments}")
            messages.append({"type": "function_call_output", "call_id": call.call_id, "output": str(result)})


QUESTIONS = sys.argv[1:] or [
    "I am taking 3 guests to Tern Rock on the boat. What will their fares cost in all?",
    "At Tern Rock, how many squares does the cliff have, and how many mornings would one team need to count them all?",
    "What is 17 times 23?",
    "Say hello in Spanish.",
]
for question in QUESTIONS:
    print("Q:", question)
    print("A:", run(question))
