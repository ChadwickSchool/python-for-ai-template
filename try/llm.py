# llm.py
import os
import sys

from openai import OpenAI

client = OpenAI()
MODEL = "gpt-6-luna"
FAST = {"effort": "none"}   # answer without reasoning first


def log(model, tokens_in, tokens_out):
    """Add one line to usage.csv for every call."""
    program = os.path.basename(sys.argv[0])
    with open("usage.csv", "a", encoding="utf-8") as f:
        f.write(f"{program},{model},{tokens_in},{tokens_out}\n")


def ask(prompt, **settings):
    """Send one prompt and return the text of the reply."""
    response = client.responses.create(model=MODEL, input=prompt, **settings)
    log(MODEL, response.usage.input_tokens, response.usage.output_tokens)
    return response.output_text
