# ex33.py
from openai import OpenAI

client = OpenAI()
MODEL = "gpt-6-luna"
PROMPT = "Write a four-word slogan for a penguin exhibit at a zoo. Reply with the slogan only."


def tally(temperature, runs=8):
    """Send the same prompt several times and count each different answer."""
    counts = {}
    for _ in range(runs):
        response = client.responses.create(
            model=MODEL,
            input=PROMPT,
            temperature=temperature,
            reasoning={"effort": "none"},
        )
        answer = response.output_text.strip()
        counts[answer] = counts.get(answer, 0) + 1
    return counts


for temperature in (0, 1):
    counts = tally(temperature)
    print(f"temperature {temperature}: {len(counts)} different answers in 8 runs")
    for answer, count in counts.items():
        print(f"   {count} x {answer}")
