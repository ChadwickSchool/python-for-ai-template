# rag.py
import json
import sys

from llm import ask
from search import search

RULES = (
    "Answer the question from the numbered sources and from nothing else. "
    "source is the number of the source that holds the answer. "
    "If the sources do not hold the answer, set found to false, source to -1, and answer to \"I don't know.\" "
    "Keep the answer under 30 words."
)
SHAPE = {
    "type": "json_schema",
    "name": "answer",
    "strict": True,
    "schema": {
        "type": "object",
        "properties": {"found": {"type": "boolean"}, "source": {"type": "integer"}, "answer": {"type": "string"}},
        "required": ["found", "source", "answer"],
        "additionalProperties": False,
    },
}


def answer(question, k=3):
    """Search, then answer. Returns a dictionary with found, source, answer, and the chunks that were sent."""
    results = search(question, k)
    sources = "\n\n".join(f"[{number}] {text}" for number, score, text in results)
    reply = json.loads(ask(f"{sources}\n\nQuestion: {question}", instructions=RULES, text={"format": SHAPE}))
    reply["results"] = results
    return reply


if __name__ == "__main__":
    print(answer(" ".join(sys.argv[1:]))["answer"])
