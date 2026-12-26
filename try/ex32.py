# ex32.py
from openai import OpenAI

client = OpenAI()
MODEL = "gpt-6-luna"

# Price of the model in dollars per one million tokens.
INPUT_PRICE = 0.10
OUTPUT_PRICE = 0.50

strings = [
    "Hi",
    "Hello, world!",
    "penguin",
    "antidisestablishmentarianism",
    "The quick brown fox jumps over the lazy dog.",
]
for text in strings:
    count = client.responses.input_tokens.count(model=MODEL, input=text)
    print(f"{count.input_tokens:>3} tokens, {len(text):>2} characters: {text}")

response = client.responses.create(model=MODEL, input="List five facts about penguins.")
usage = response.usage
print(usage.input_tokens, usage.output_tokens, usage.total_tokens)
print("reasoning tokens:", usage.output_tokens_details.reasoning_tokens)
cost = usage.input_tokens / 1_000_000 * INPUT_PRICE + usage.output_tokens / 1_000_000 * OUTPUT_PRICE
print(f"This call cost ${cost:.6f}")
print(f"A thousand calls like it cost ${cost * 1000:.2f}")

# A cap on the output. The model thinks before it writes, and the thinking counts.
capped = client.responses.create(model=MODEL, input="List five facts about penguins.", max_output_tokens=20)
print(capped.status, capped.incomplete_details.reason)
print(capped.usage.output_tokens, repr(capped.output_text))

# The same cap with the thinking turned off.
capped = client.responses.create(
    model=MODEL,
    input="List five facts about penguins.",
    max_output_tokens=20,
    reasoning={"effort": "none"},
)
print(capped.status, capped.usage.output_tokens, repr(capped.output_text))
