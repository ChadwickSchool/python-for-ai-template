# agent.py
import json

from llm import MODEL, client, log


def run(question, functions, descriptions, instructions=None, limit=5):
    """Let the model call tools until it answers. Returns the answer and a list of every call."""
    messages = [{"role": "user", "content": question}]
    calls_made = []
    for step in range(limit):
        response = client.responses.create(model=MODEL, input=messages, tools=descriptions, instructions=instructions)
        log(MODEL, response.usage.input_tokens, response.usage.output_tokens)
        messages += response.output
        calls = [item for item in response.output if item.type == "function_call"]
        if not calls:
            return response.output_text, calls_made
        for call in calls:
            try:
                result = str(functions[call.name](**json.loads(call.arguments)))
            except Exception as error:
                result = f"ERROR {type(error).__name__}: {error}"
            calls_made.append((step + 1, call.name, call.arguments, result))
            messages.append({"type": "function_call_output", "call_id": call.call_id, "output": result})
    return None, calls_made
