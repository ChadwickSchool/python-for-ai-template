# ex31.py
from openai import OpenAI

client = OpenAI()
MODEL = "gpt-6-luna"
QUESTION = "Why is the sky blue?"

styles = [
    "Answer in one short sentence.",
    "Answer as a pirate, in one short sentence.",
    "Answer with a question, in one short sentence.",
]
for style in styles:
    response = client.responses.create(model=MODEL, instructions=style, input=QUESTION)
    print(style)
    print("  ", response.output_text)

# The same thing with a list of messages. Each message has a role.
messages = [
    {"role": "developer", "content": "Answer in exactly three words."},
    {"role": "user", "content": QUESTION},
]
response = client.responses.create(model=MODEL, input=messages)
print(response.output_text)
print(len(response.output_text.split()))

# An assistant message is something the model said earlier.
messages = [
    {"role": "user", "content": "Pick a number from 1 to 10 and tell me."},
    {"role": "assistant", "content": "7"},
    {"role": "user", "content": "Double it. Reply with the number only."},
]
response = client.responses.create(model=MODEL, input=messages)
print(response.output_text)
