# ex43.py
import json

from llm import ask
from prompts import summary_prompt

FILE = "data/handbook.txt"
FIRST, LAST = 2, 8   # which paragraphs to use

with open(FILE, encoding="utf-8") as f:
    paragraphs = [p.strip() for p in f.read().split("\n\n") if p.strip()]
passage = "\n\n".join(paragraphs[FIRST:LAST])
print(len(passage.split()), "words in the passage")

for sentences in (1, 3, 6):
    summary = ask(summary_prompt(passage, sentences))
    print(f"--- {sentences}, {len(summary.split())} words")
    print(summary)

SHAPE = {
    "type": "json_schema",
    "name": "facts",
    "strict": True,
    "schema": {
        "type": "object",
        "properties": {
            "facts": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {"fact": {"type": "string"}, "quote": {"type": "string"}},
                    "required": ["fact", "quote"],
                    "additionalProperties": False,
                },
            }
        },
        "required": ["facts"],
        "additionalProperties": False,
    },
}
prompt = f"Pull eight facts with a number in them out of this text. For each one, copy the exact words that prove it.\n\n{passage}"
facts = json.loads(ask(prompt, text={"format": SHAPE}))["facts"]
print("--- facts")
flat = " ".join(passage.split())
for item in facts:
    found = " ".join(item["quote"].split()) in flat
    print("in the text" if found else "NOT FOUND  ", "|", item["fact"], "|", item["quote"])
