# ex30.py
from openai import OpenAI

client = OpenAI()
MODEL = "gpt-6-luna"

response = client.responses.create(
    model=MODEL,
    input="In one sentence, what is a penguin?",
)

print(response.output_text)
print("---")
print(type(response).__name__)
print(response.id[:5], response.model, response.status)
print(response.usage.input_tokens, response.usage.output_tokens, response.usage.total_tokens)
for item in response.output:
    print(item.type)
    if item.type == "message":
        print(item.role, item.content[0].type, item.content[0].text == response.output_text)
