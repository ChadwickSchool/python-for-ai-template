# ex59.py
import json

from llm import MODEL, client, log
from tools import DESCRIPTIONS, FUNCTIONS

QUESTION = "I am taking 3 guests to Tern Rock on the boat. What will their fares cost in all?"
messages = [{"role": "user", "content": QUESTION}]


def step(number):
    """One call to the model. Run whatever it asks for and add the results to messages."""
    response = client.responses.create(model=MODEL, input=messages, tools=DESCRIPTIONS)
    log(MODEL, response.usage.input_tokens, response.usage.output_tokens)
    messages.extend(response.output)
    print(f"step {number}: {[item.type for item in response.output]}")
    for item in response.output:
        if item.type == "function_call":
            result = FUNCTIONS[item.name](**json.loads(item.arguments))
            print(f"  {item.name} {item.arguments} gives {str(result)[:60]!r}")
            messages.append({"type": "function_call_output", "call_id": item.call_id, "output": str(result)})
    if response.output_text:
        print("  says:", response.output_text)


step(1)
step(2)
step(3)
print(len(messages), "items in messages")
