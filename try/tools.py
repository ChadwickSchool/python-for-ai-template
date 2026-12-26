# tools.py
from corpus import by_paragraph, load


def calculate(a, operation, b):
    if operation == "add":
        return a + b
    if operation == "subtract":
        return a - b
    if operation == "multiply":
        return a * b
    return a / b


def find_word(word):
    """Every chunk of the handbook with this word in it, up to three."""
    found = [chunk for chunk in by_paragraph(load()) if word.lower() in chunk.lower()]
    return "\n\n".join(found[:3]) or f"No section has the word {word}."


def describe(name, description, **parameters):
    """The dictionary that tells the model about a tool."""
    return {
        "type": "function",
        "name": name,
        "description": description,
        "parameters": {"type": "object", "properties": parameters, "required": list(parameters), "additionalProperties": False},
        "strict": True,
    }


FUNCTIONS = {"calculate": calculate, "find_word": find_word}
DESCRIPTIONS = [
    describe(
        "calculate",
        "Do one step of arithmetic on two numbers.",
        a={"type": "number"},
        operation={"type": "string", "enum": ["add", "subtract", "multiply", "divide"]},
        b={"type": "number"},
    ),
    describe("find_word", "Find sections of the Tern Rock handbook that contain one word.", word={"type": "string"}),
]
