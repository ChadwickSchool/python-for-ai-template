# study.py
import json
import time

import openai

from llm import FAST, MODEL, client, log

RULES = "You are a study helper for a high school student. Keep every reply under 60 words. Ask a question back when it helps."
QUIZ = {
    "type": "json_schema",
    "name": "quiz",
    "strict": True,
    "schema": {
        "type": "object",
        "properties": {
            "questions": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "question": {"type": "string"},
                        "choices": {"type": "array", "items": {"type": "string"}},
                        "correct": {"type": "integer", "description": "the position of the right choice, from 0"},
                    },
                    "required": ["question", "choices", "correct"],
                    "additionalProperties": False,
                },
            }
        },
        "required": ["questions"],
        "additionalProperties": False,
    },
}


def send(messages, tries=3, **settings):
    """Stream one reply, printing it as it comes. Try again if the network fails."""
    for attempt in range(tries):
        try:
            for event in client.responses.create(model=MODEL, input=messages, stream=True, **settings):
                if event.type == "response.output_text.delta" and "text" not in settings:
                    print(event.delta, end="", flush=True)
                elif event.type == "response.completed":
                    usage = event.response.usage
                    log(MODEL, usage.input_tokens, usage.output_tokens)
                    return event.response
        except (openai.APIConnectionError, openai.RateLimitError, openai.InternalServerError):
            time.sleep(2 ** attempt)
    return None


def quiz(history):
    """Three questions about whatever the conversation has been about."""
    request = {"role": "user", "content": "Write 3 multiple choice questions, with 4 choices each, about what we discussed."}
    response = send(history + [request], reasoning=FAST, text={"format": QUIZ})
    if response is None:
        return "The quiz did not load."
    score = 0
    for item in json.loads(response.output_text)["questions"]:
        print(item["question"])
        for number, choice in enumerate(item["choices"], 1):
            print(f"  {number}. {choice}")
        if input("Your number: ") == str(item["correct"] + 1):
            score += 1
            print("Right.")
        else:
            print("The answer is", item["choices"][item["correct"]])
    return f"I took a quiz and got {score} of 3."


history = [{"role": "developer", "content": RULES}]
print("Ask anything. /quiz tests you. /quit stops.")
while True:
    text = input("You: ").strip()
    if text == "/quit":
        break
    if text == "/quiz":
        result = quiz(history)
        print(result)
        history.append({"role": "user", "content": result})
        continue
    history.append({"role": "user", "content": text})
    response = send(history)
    print()
    if response is None:
        print("No reply. Check the network.")
        history.pop()
    else:
        history += response.output
