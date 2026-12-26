# ex35.py
import time

from openai import OpenAI

client = OpenAI()
MODEL = "gpt-6-luna"

start = time.perf_counter()
stream = client.responses.create(
    model=MODEL,
    input="Count from 1 to 15, one number per line.",
    stream=True,
)

pieces = []
kinds = {}
first_piece_at = None
for event in stream:
    kinds[event.type] = kinds.get(event.type, 0) + 1
    if event.type == "response.output_text.delta":
        if first_piece_at is None:
            first_piece_at = time.perf_counter() - start
        pieces.append(event.delta)
        print(event.delta, end="", flush=True)
    elif event.type == "response.completed":
        final = event.response

print()
print("---")
print(len(pieces), "pieces")
print("".join(pieces) == final.output_text)
print(final.usage.output_tokens, "output tokens")
print(f"first piece after {first_piece_at:.2f} seconds, all of it after {time.perf_counter() - start:.2f}")
for kind, count in kinds.items():
    print(count, kind)
