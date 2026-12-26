# ex42.py
from openai import OpenAI

client = OpenAI()
MODEL = "gpt-6-luna"

QUESTIONS = [
    "At Tern Rock Field Station, what time does the morning boat leave the mainland?",
    "At Tern Rock Field Station, how many beds does the bunkhouse have?",
    "Who is the station manager at Tern Rock Field Station?",
]

for question in QUESTIONS:
    print("Q:", question)
    response = client.responses.create(model=MODEL, input=f"{question} Answer in one sentence.")
    print("A:", response.output_text)
    print()
