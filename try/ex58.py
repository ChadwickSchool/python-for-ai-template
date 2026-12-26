# ex58.py
import json

from llm import MODEL, client, log

TIMES = {"saturday": "7:40 and 13:00", "sunday": "9:10", "wednesday": "7:40"}


def boat_times(day):
    """The boats that leave the mainland on one day of the week."""
    return TIMES.get(day.lower(), "7:40 and 12:20")


# What the model is told about the function. It never sees the code.
BOAT_TOOL = {
    "type": "function",
    "name": "boat_times",
    "description": "Get the times that boats leave the mainland for the island on one day of the week.",
    "parameters": {
        "type": "object",
        "properties": {"day": {"type": "string", "description": "A day of the week, such as Monday"}},
        "required": ["day"],
        "additionalProperties": False,
    },
    "strict": True,
}

for question in ("When can I get to the island on Saturday?", "What is a tern?"):
    response = client.responses.create(model=MODEL, input=question, tools=[BOAT_TOOL])
    log(MODEL, response.usage.input_tokens, response.usage.output_tokens)
    print("Q:", question)
    for item in response.output:
        print("  item:", item.type)
        if item.type == "function_call":
            print("  the model asks for:", item.name, item.arguments)
            arguments = json.loads(item.arguments)
            print("  Python answers:", boat_times(**arguments))
    print("  text:", repr(response.output_text[:80]))
