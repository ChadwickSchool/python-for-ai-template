# ex34.py
from openai import OpenAI

client = OpenAI()
MODEL = "gpt-6-luna"

history = [{"role": "developer", "content": "You are a friendly study helper. Keep every reply under 25 words."}]

print("Type quit to stop.")
while True:
    text = input("You: ")
    if text == "quit":
        break
    history.append({"role": "user", "content": text})
    response = client.responses.create(model=MODEL, input=history)
    print("Bot:", response.output_text)
    history += response.output   # keep what the model said, so it can see it next time
    print(f"   ({len(history)} items in history, {response.usage.input_tokens} input tokens)")

print("Goodbye.")
