# fakes.py
from types import SimpleNamespace


def says(text):
    """A made-up response that is an answer."""
    return SimpleNamespace(output=[SimpleNamespace(type="message")], output_text=text, usage=SimpleNamespace(total_tokens=10))


def wants(name, arguments):
    """A made-up response that asks for a tool."""
    call = SimpleNamespace(type="function_call", name=name, arguments=arguments, call_id="call_1")
    return SimpleNamespace(output=[call], output_text="", usage=SimpleNamespace(total_tokens=10))


class FakeClient:
    """Has client.responses.create, like the real one. It plays back a script and keeps what it was sent."""

    def __init__(self, *script):
        self.script = list(script)
        self.sent = []
        self.responses = self

    def create(self, **request):
        self.sent.append(list(request["input"]))
        return self.script.pop(0)
