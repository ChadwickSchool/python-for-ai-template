# conversation.py
import json
from dataclasses import dataclass, field


@dataclass
class Turn:
    question: str
    answer: str
    calls: list = field(default_factory=list)
    tokens: int = 0


class Conversation:
    """A chat that remembers, with tools and a record of every turn."""

    def __init__(self, client, model, instructions, functions=None, descriptions=None, limit=5):
        self.client = client
        self.model = model
        self.instructions = instructions
        self.functions = functions or {}
        self.descriptions = descriptions or []
        self.limit = limit
        self.messages = []
        self.turns = []

    def ask(self, question):
        turn = Turn(question, "I ran out of steps.")
        self.messages.append({"role": "user", "content": question})
        for step in range(self.limit):
            response = self.client.responses.create(
                model=self.model, instructions=self.instructions, input=self.messages, tools=self.descriptions
            )
            turn.tokens += response.usage.total_tokens
            self.messages += response.output
            calls = [item for item in response.output if item.type == "function_call"]
            if not calls:
                turn.answer = response.output_text
                break
            for call in calls:
                self.messages.append({"type": "function_call_output", "call_id": call.call_id, "output": self.use(call)})
                turn.calls.append(f"{call.name} {call.arguments}")
        self.turns.append(turn)
        return turn

    def use(self, call):
        """Run one tool. A failure becomes text that the model can read."""
        try:
            return str(self.functions[call.name](**json.loads(call.arguments)))
        except Exception as error:
            return f"ERROR {type(error).__name__}: {error}"

    def __repr__(self):
        return f"Conversation({len(self.turns)} turns, {sum(turn.tokens for turn in self.turns)} tokens)"
