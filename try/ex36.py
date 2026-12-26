# ex36.py
import time

import openai
from openai import OpenAI

MODEL = "gpt-6-luna"

# 1. A wrong key.
bad_client = OpenAI(api_key="sk-this-key-is-wrong", max_retries=0)
try:
    bad_client.responses.create(model=MODEL, input="Hello")
except openai.AuthenticationError as error:
    print("AuthenticationError", error.status_code)

# 2. A model that does not exist.
client = OpenAI(max_retries=0)
try:
    client.responses.create(model="gpt-penguin-9", input="Hello")
except openai.APIStatusError as error:
    print(type(error).__name__, error.status_code)

# 3. A timeout far too short to finish.
hurried = OpenAI(timeout=0.001, max_retries=0)
try:
    hurried.responses.create(model=MODEL, input="Hello")
except openai.APITimeoutError:
    print("APITimeoutError")
except openai.APIConnectionError:
    print("APIConnectionError")


# 4. Try again, waiting longer each time.
def ask(prompt, tries=4):
    wait = 1
    for attempt in range(1, tries + 1):
        try:
            # The first two attempts use the hurried client, so they fail on purpose.
            use = hurried if attempt <= 2 else client
            return use.responses.create(model=MODEL, input=prompt).output_text
        except (openai.APIConnectionError, openai.RateLimitError, openai.InternalServerError) as error:
            print(f"attempt {attempt} failed with {type(error).__name__}. Waiting {wait} seconds.")
            time.sleep(wait)
            wait = wait * 2
    return None


print(ask("Reply with the single word: ready"))
