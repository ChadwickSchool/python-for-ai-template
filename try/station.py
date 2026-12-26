# station.py
from conversation import Conversation
from llm import MODEL, client
from search import search
from tools import calculate, describe, DESCRIPTIONS

RULES = (
    "You answer questions for volunteers at Tern Rock Field Station. "
    "Use search_handbook for anything about the station, and use only what it returns. "
    "If the handbook does not say, answer: I don't know. Keep answers under 40 words."
)


def search_handbook(question):
    return "\n\n".join(f"[{number}] {text}" for number, score, text in search(question))


def start():
    """A new conversation with the handbook and the calculator."""
    functions = {"search_handbook": search_handbook, "calculate": calculate}
    tools = [describe("search_handbook", "Search the station handbook by meaning.", question={"type": "string"}), DESCRIPTIONS[0]]
    return Conversation(client, MODEL, RULES, functions, tools)
