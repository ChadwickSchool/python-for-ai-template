# ex65.py
import time

from openai import OpenAI

from llm import MODEL, client

local = OpenAI(base_url="http://localhost:11434/v1/", api_key="not needed", max_retries=0)
LOCAL_MODEL = "gemma3:1b"

PROMPTS = [
    "In one sentence, what is a penguin?",
    "What is 17 times 23? Reply with the number only.",
    "Reply with only the third word of this sentence: Seven gulls stole my lunch.",
    'Label this message password, hardware, software, or network. Reply with the label only. "My screen has a crack"',
    "At Tern Rock Field Station, what time does the morning boat leave?",
]

for prompt in PROMPTS:
    print("Q:", prompt)
    for name, use, model in (("hosted", client, MODEL), ("laptop", local, LOCAL_MODEL)):
        start = time.perf_counter()
        response = use.responses.create(model=model, input=prompt)
        print(f"  {name} {time.perf_counter() - start:5.1f} s: {response.output_text.strip().splitlines()[0]}")
