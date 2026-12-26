# ex29.py
import os

key = os.environ.get("OPENAI_API_KEY")
print(key is not None)
print(len(key) > 20, key.startswith("sk-"))
