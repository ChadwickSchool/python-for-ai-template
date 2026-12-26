# ex39.py
import json

from llm import FAST, ask

NOTICE = """The spring bird count is on Saturday, April 17. Meet at the boathouse
at 6:45 in the morning. We need twelve volunteers. Bring boots and a pencil."""

FIELDS = {"event": str, "date": str, "start_time": str, "volunteers": int}


def check(reply):
    """Turn a reply into a dictionary. Return the data and the problem. One of them is None."""
    try:
        data = json.loads(reply)
    except json.JSONDecodeError as error:
        return None, f"not JSON: {error}"
    for field, kind in FIELDS.items():
        if field not in data:
            return None, f"no field named {field}"
        if not isinstance(data[field], kind):
            return None, f"{field} is {type(data[field]).__name__} and should be {kind.__name__}"
    return data, None


# 1. Ask for the facts.
loose = ask(f"List the event, the date, the start time, and the number of volunteers.\n\n{NOTICE}", reasoning=FAST)
print(loose)
print("problem:", check(loose)[1])

# 2. Ask for JSON.
asked = ask(f"Give the event, date, start time, and volunteers in this notice as JSON.\n\n{NOTICE}", reasoning=FAST)
print(asked)
print("problem:", check(asked)[1])

# 3. Send the shape of the answer with the request. The API holds the model to it.
SHAPE = {
    "type": "json_schema",
    "name": "notice",
    "strict": True,
    "schema": {
        "type": "object",
        "properties": {
            "event": {"type": "string"},
            "date": {"type": "string"},
            "start_time": {"type": "string"},
            "volunteers": {"type": "integer"},
        },
        "required": ["event", "date", "start_time", "volunteers"],
        "additionalProperties": False,
    },
}
strict = ask(NOTICE, reasoning=FAST, text={"format": SHAPE})
print(strict)
data, problem = check(strict)
print("problem:", problem)
if data:
    print(data["event"], "needs", data["volunteers"] + 1, "people with the leader")
